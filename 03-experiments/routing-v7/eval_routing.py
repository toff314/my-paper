#!/usr/bin/env python3
"""评估组合状态与风险—覆盖路由：状态分类、配对检验、OOD 端到端动作指标。"""
import os, sys, json, csv, math, re, collections, argparse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, '脚本'))
from ega import judge_answerability as rule_k
TIERS = ['可答', '条件不足', '不可比', '不可观测']
GOLD_STATE = {
    '可答': ('否', '有', '不需要'),
    '条件不足': ('是', None, None),
    '不可比': ('否', '无', '不需要'),
    '不可观测': ('否', '有', '需要'),
}
ACTION = {'可答': 'answer', '条件不足': 'clarify', '不可比': 'abstain_incomparable', '不可观测': 'abstain_unobservable'}

def load_sets():
    sets = {}
    p = os.path.join(ROOT, 'independent/out-120-3p/independent-gold.jsonl')
    sets['ind120'] = [{'id': x['id'], 'question': x['question'], 'gold_tier': x['tier']} for x in (json.loads(l) for l in open(p))]
    p = os.path.join(ROOT, 'ood-round2/题库-不可答90题-论文可用.csv')
    sets['ood85'] = [{'id': r['id'], 'question': r['question'], 'gold_tier': r['tier_hint']} for r in csv.DictReader(open(p, encoding='utf-8-sig'))]
    rows = list(csv.DictReader(open(os.path.join(ROOT, 'annotation-batch/annotate-60-B.csv'), encoding='utf-8-sig')))
    sets['dev60'] = [{'id': r['id'], 'question': r['问题'], 'gold_tier': r['可答性（四档）']} for r in rows]
    return sets

def grams(q):
    q = re.sub(r'\s+', '', q)
    return collections.Counter(q[i:i+2] for i in range(len(q)-1)) or collections.Counter([q])

def jaccard(a, b):
    if not a or not b: return 0.0
    return sum((a & b).values()) / sum((a | b).values())

def retrieval_k(train, q):
    g = grams(q)
    best = max(train, key=lambda x: jaccard(grams(x['question']), g))
    return best['gold_tier']

def nb_k(train, q):
    # 多项式朴素贝叶斯（字符 bigram，Laplace 平滑）
    if not hasattr(nb_k, 'model'):
        vocab = collections.defaultdict(int); cls = collections.defaultdict(collections.Counter); prior = collections.Counter()
        for x in train:
            gg = grams(x['question']); prior[x['gold_tier']] += 1
            for k, v in gg.items():
                vocab[k] += v; cls[x['gold_tier']][k] += v
        nb_k.model = (vocab, cls, prior)
    vocab, cls, prior = nb_k.model
    V = len(vocab) + 1
    scores = {}
    for t in TIERS:
        s = math.log((prior[t] + 1) / (len(train) + 4))
        total = sum(cls[t].values()) + V
        for k, v in grams(q).items():
            s += v * math.log((cls[t].get(k, 0) + 1) / total)
        scores[t] = s
    return max(scores, key=scores.get)

def load_llm_preds(name, dataset, suffix='_v4'):
    p = os.path.join(HERE, f'{name}_{dataset}{suffix}.json')
    if not os.path.exists(p): return {}
    return {x['id']: x for x in json.load(open(p))}

def load_single_llm(dataset):
    p = os.path.join(ROOT, 'k-llm-baseline', f'{dataset}.json')
    if not os.path.exists(p): return {}
    return {x['id']: x for x in json.load(open(p))}

def fleiss(cols):
    # cols: list of list labels for n items × r annotators
    n = len(cols); r = len(cols[0]) if n else 0
    cats = sorted({v for row in cols for v in row})
    counts = [[row.count(c) for c in cats] for row in cols]
    P = [sum(x*(x-1) for x in row) / (r*(r-1)) for row in counts]
    pj = [sum(row[j] for row in counts) / (n*r) for j in range(len(cats))]
    Pbar = sum(P)/n; Pe = sum(p*p for p in pj)
    return (Pbar-Pe)/(1-Pe) if Pe < 1 else 1.0

def state_metrics(preds, items):
    # preds: id -> pred tier
    pairs = [(items[i]['gold_tier'], preds.get(items[i]['id'], 'UNPARSED')) for i in range(len(items))]
    valid = [(g, p) for g, p in pairs if p in TIERS]
    n = len(pairs)
    acc = sum(g == p for g, p in pairs)/n
    per = {}
    for t in TIERS:
        tp = sum(g == t and p == t for g, p in pairs)
        fp = sum(g != t and p == t for g, p in pairs)
        fn = sum(g == t and p != t for g, p in pairs)
        pr = tp/(tp+fp) if tp+fp else 0; rc = tp/(tp+fn) if tp+fn else 0
        f1 = 2*pr*rc/(pr+rc) if pr+rc else 0
        per[t] = dict(tp=tp, fp=fp, fn=fn, p=round(pr,3), r=round(rc,3), f1=round(f1,3))
    macro = sum(v['f1'] for v in per.values())/4
    return dict(n=n, bad=n-len(valid), acc=round(acc,4), macro_f1=round(macro,4), per=per)

def exact_mcnemar(pred_a, pred_b, gold, ids):
    # H0: two methods have same error rate; two-sided exact binomial on discordant pairs
    b = sum((pred_a.get(i) == g) and (pred_b.get(i) != g) for i, g in zip(ids, gold))
    c = sum((pred_a.get(i) != g) and (pred_b.get(i) == g) for i, g in zip(ids, gold))
    n = b + c
    if n == 0: return dict(b=0, c=0, p=1.0)
    tail = sum(math.comb(n, k) for k in range(0, min(b, c)+1)) / (2**n)
    return dict(b=b, c=c, p=round(min(1.0, 2*tail), 6))

def eval_all():
    sets = load_sets()
    dev = sets['dev60']
    datasets = ['dev60', 'ind120', 'ood85']
    # baseline predictions
    base = {}
    for ds in datasets:
        items = sets[ds]
        base[ds] = {
            'rule_k': {x['id']: rule_k(x['question']) for x in items},
            'retrieval_k': {x['id']: retrieval_k(dev, x['question']) for x in items},
            'nb': {x['id']: nb_k(dev, x['question']) for x in items},
        }
        single = load_single_llm(ds)
        if single:
            base[ds]['single_llm_k26'] = {i: x['pred'] for i, x in single.items()}
        for sm in ['kimi-for-coding', 'k3.2-flash']:
            sp = os.path.join(HERE, f'single_{sm}_{ds}.json')
            if os.path.exists(sp):
                base[ds][f'single_{sm}'] = {x['id']: x['pred'] for x in json.load(open(sp))}
    # combo models
    models = ['k2.6', 'kimi-for-coding', 'k3.2-flash']
    combo = {}
    for ds in datasets:
        combo[ds] = {}
        for m in models:
            recs = load_llm_preds(m, ds)
            if recs:
                combo[ds][f'combo_v4_{m}'] = {i: x['pred_tier'] for i, x in recs.items()}
                combo[ds][f'combo_v4_{m}@0.9'] = {i: (x['pred_tier'] if (x['pred_tier'] != '可答' or float(x.get('confidence',1)) >= 0.9) else '降级') for i, x in recs.items()}

    report = {'state_metrics': {}, 'mcnemar': {}, 'per_item_file': 'predictions-per-item.jsonl'}
    per_item = []
    for ds in datasets:
        items = sets[ds]; ids = [x['id'] for x in items]; gold = [x['gold_tier'] for x in items]
        methods = {**{k: v for k, v in base[ds].items()}, **combo[ds]}
        # remove single_llm alias duplicate
        report['state_metrics'][ds] = {k: state_metrics(v, items) for k, v in methods.items()}
        # comparisons vs rule_k and single_llm_k26
        for m, preds in methods.items():
            for ref in ['rule_k', 'single_llm_k26']:
                if ref in methods and m != ref:
                    report['mcnemar'][f'{ds}:{m}_vs_{ref}'] = exact_mcnemar(preds, methods[ref], gold, ids)
        for i, it in enumerate(items):
            rec = {'dataset': ds, 'id': it['id'], 'question': it['question'], 'gold_tier': it['gold_tier']}
            for m, preds in methods.items(): rec[m] = preds.get(it['id'], '')
            per_item.append(rec)
    # dimension metrics for combo models (canonical gold state; wildcard N/A)
    dim_report = {}
    for ds in datasets:
        items = sets[ds]
        for m in models:
            recs = load_llm_preds(m, ds)
            if not recs: continue
            byid = recs
            stats = collections.defaultdict(lambda: [0, 0])
            for it in items:
                g = it['gold_tier']; exp = GOLD_STATE[g]
                r = byid.get(it['id'], {})
                st = r.get('pred_state', {})
                # C always
                stats['C'][1] += 1; stats['C'][0] += (st.get('C') == exp[0])
                if exp[1] is not None:
                    stats['M'][1] += 1; stats['M'][0] += (st.get('M') == exp[1])
                if exp[2] is not None:
                    stats['O'][1] += 1; stats['O'][0] += (st.get('O') == exp[2])
            dim_report[f'{ds}:{m}'] = {k: dict(correct=v[0], n=v[1], acc=round(v[0]/v[1],3) if v[1] else None) for k, v in stats.items()}
    report['dimension_metrics'] = dim_report
    json.dump(report, open(os.path.join(HERE, 'state-eval.json'), 'w'), ensure_ascii=False, indent=1)
    with open(os.path.join(HERE, 'predictions-per-item.jsonl'), 'w') as f:
        for r in per_item: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    # markdown
    lines = ['# 组合状态与判定器结果（routing-v7）', '']
    for ds in datasets:
        lines += [f'## {ds} 状态分类', '', '| 方法 | acc | macro-F1 | 可答 R | 条件不足 R | 不可比 R | 不可观测 R |', '|---|---:|---:|---:|---:|---:|---:|']
        for m, s in report['state_metrics'][ds].items():
            per = s['per']
            lines.append(f"| {m} | {s['acc']:.1%} | {s['macro_f1']:.3f} | {per['可答']['r']:.3f} | {per['条件不足']['r']:.3f} | {per['不可比']['r']:.3f} | {per['不可观测']['r']:.3f} |")
        lines.append('')
    lines += ['## 配对检验（精确 McNemar）', '', '| 对比 | b | c | p |', '|---|---:|---:|---:|']
    for k, v in report['mcnemar'].items():
        lines.append(f"| {k} | {v['b']} | {v['c']} | {v['p']:.4g} |")
    lines += ['', '## 维度准确率（组合状态模型）', '', '| 设置 | C | M | O |', '|---|---:|---:|---:|']
    for k, v in dim_report.items():
        lines.append(f"| {k} | {v['C']['acc']} ({v['C']['correct']}/{v['C']['n']}) | {v['M']['acc']} ({v['M']['correct']}/{v['M']['n']}) | {v['O']['acc']} ({v['O']['correct']}/{v['O']['n']}) |")
    open(os.path.join(HERE, 'state-eval.md'), 'w').write('\n'.join(lines) + '\n')
    print('\n'.join(lines[:40]))

if __name__ == '__main__':
    eval_all()
