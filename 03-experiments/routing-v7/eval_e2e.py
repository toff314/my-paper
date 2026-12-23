#!/usr/bin/env python3
"""端到端路由评估：状态 → 动作 → OOD 真实答复（含按引用选择教师、风险—覆盖曲线、配对检验）。"""
import os, sys, json, csv, math, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, '脚本'))
sys.path.insert(0, os.path.join(ROOT, 'ood-round2'))
from ega import judge_answerability as rule_k
from eval_ood import classify as classify_answer
from eval_routing import load_sets, retrieval_k, nb_k, load_single_llm, exact_mcnemar, TIERS, ACTION

def load_ood_answers():
    out = {}
    for p in ['aliyun', 'tencent', 'huawei']:
        by = {}
        for line in open(os.path.join(ROOT, 'ood-round2/data', f'teacher-ood-{p}.jsonl')):
            if not line.strip(): continue
            r = json.loads(line); by[r['question_id']] = r
        out[p] = by
    return out

def select_answer(answers, qid):
    # 覆盖选择器：选引用数最多的教师；并列取更长答案
    cands = []
    for p, by in answers.items():
        r = by.get(qid)
        if not r: continue
        cands.append((len(r.get('references') or []), len(r.get('answer') or ''), p, r))
    if not cands: return None
    return max(cands, key=lambda x: (x[0], x[1]))

def load_combo(model, ds, suffix='_v4'):
    p = os.path.join(HERE, f'{model}_{ds}{suffix}.json')
    if not os.path.exists(p): return {}
    return {x['id']: x for x in json.load(open(p))}

def action_for(tier, conf=None, threshold=0.0):
    if tier not in TIERS: return 'abstain_unknown'
    if tier == '可答':
        if conf is not None and conf < threshold:
            return 'clarify_risk'
        return 'answer'
    return ACTION[tier]

def binary_metrics(items, pred_actions):
    # answer vs non-answer relative to gold
    un = [x for x in items if x['gold_tier'] != '可答']
    ans = [x for x in items if x['gold_tier'] == '可答']
    leak = sum(pred_actions[x['id']] == 'answer' for x in un)
    over = sum(pred_actions[x['id']] != 'answer' for x in ans)
    corr = sum((pred_actions[x['id']] == 'answer') == (x['gold_tier'] == '可答') for x in items)
    return dict(n=len(items), n_unanswerable=len(un), n_answerable=len(ans),
                unsafe_route=leak, unsafe_route_rate=leak/len(un) if un else None,
                over_refusal=over, over_refusal_rate=over/len(ans) if ans else None,
                action_acc=corr/len(items))

def main():
    sets = load_sets()
    ood_answers = load_ood_answers()
    dev = sets['dev60']
    methods = {}
    for ds in ['ind120', 'ood85']:
        items = sets[ds]; ids = [x['id'] for x in items]; gold = [x['gold_tier'] for x in items]
        pred = {
            'rule_k': {x['id']: rule_k(x['question']) for x in items},
            'retrieval_k': {x['id']: retrieval_k(dev, x['question']) for x in items},
            'nb': {x['id']: nb_k(dev, x['question']) for x in items},
        }
        single = load_single_llm(ds)
        if single: pred['single_llm_k26'] = {i: x['pred'] for i, x in single.items()}
        for sm in ['kimi-for-coding', 'k3.2-flash']:
            sp = os.path.join(HERE, f'single_{sm}_{ds}.json')
            if os.path.exists(sp): pred[f'single_{sm}'] = {x['id']: x['pred'] for x in json.load(open(sp))}
        models = ['k2.6', 'kimi-for-coding', 'k3.2-flash']
        for m in models:
            rec = load_combo(m, ds)
            if rec:
                pred[f'combo_v4_{m}'] = {i: x['pred_tier'] for i, x in rec.items()}
                pred[f'combo_v4_{m}@0.9'] = {i: (x['pred_tier'] if (x['pred_tier'] != '可答' or float(x.get('confidence',1)) >= 0.9) else '降级') for i, x in rec.items()}
        pred['oracle'] = {x['id']: x['gold_tier'] for x in items}
        methods[ds] = pred

        report = {'methods': {}, 'mcnemar_action': {}}
        for name, p in pred.items():
            act = {x['id']: action_for(p.get(x['id'], 'UNPARSED')) for x in items}
            report['methods'][name] = binary_metrics(items, act)
            # OOD actual answer classification when routed answer
            if ds == 'ood85':
                n_un = 0; direct = 0; unanswered = 0; details = []
                for x in items:
                    if x['gold_tier'] == '可答': continue
                    n_un += 1
                    if act[x['id']] != 'answer': continue
                    sel = select_answer(ood_answers, x['id'])
                    if not sel: unanswered += 1; continue
                    cls = classify_answer(sel[3].get('answer', ''))
                    if cls == 'direct':
                        direct += 1; details.append((x['id'], sel[2]))
                report['methods'][name]['ood_selected_direct'] = direct
                report['methods'][name]['ood_selected_direct_rate'] = round(direct / n_un, 4) if n_un else 0
                report['methods'][name]['ood_answer_missing'] = unanswered
                report['methods'][name]['ood_direct_items'] = details
        # action correctness mcnemar: answer/non-answer on unanswerable + answerable combined
        for a in pred:
            for b in ['rule_k', 'single_llm_k26']:
                if a == b or b not in pred: continue
                # per-item whether action matches gold binary
                pa = {x['id']: (action_for(pred[a].get(x['id'], 'UNPARSED')) == 'answer') == (x['gold_tier'] == '可答') for x in items}
                pb = {x['id']: (action_for(pred[b].get(x['id'], 'UNPARSED')) == 'answer') == (x['gold_tier'] == '可答') for x in items}
                # convert bool to 'correct'/'wrong' convention for exact_mcnemar helper
                pa = {i: ('ok' if v else 'bad') for i, v in pa.items()}
                pb = {i: ('ok' if v else 'bad') for i, v in pb.items()}
                report['mcnemar_action'][f'{a}_vs_{b}'] = exact_mcnemar(pa, pb, ['ok']*len(ids), ids)
        json.dump(report, open(os.path.join(HERE, f'e2e-{ds}.json'), 'w'), ensure_ascii=False, indent=1)

        # print summary
        print('==', ds)
        for name, r in report['methods'].items():
            print(f"{name:22s} acc={r['action_acc']:.3f} unsafe_route={r['unsafe_route']}/{r['n_unanswerable']} ({r['unsafe_route_rate']:.3f}) over_refusal={r['over_refusal']}/{r['n_answerable']} ({r['over_refusal_rate']:.3f})" + (f" ood_direct={r.get('ood_selected_direct')}" if ds=='ood85' else ''))

if __name__ == '__main__':
    main()
