#!/usr/bin/env python3
"""LLM 判定器基线（prompting-only）：用当前可用 Anthropic 兼容端点（Kimi k2.6）判断四档可答性。

在 120 条独立命题集、OOD 85 题、60 dev 题上评估，输出逐题 jsonl 与汇总 md。
"""
import os, json, csv, collections, concurrent.futures, requests, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # 03-experiments
BASE = os.environ.get('ANTHROPIC_BASE_URL', '').rstrip('/')
KEY = os.environ.get('ANTHROPIC_AUTH_TOKEN') or os.environ.get('ANTHROPIC_API_KEY')
MODEL = os.environ.get('ANTHROPIC_MODEL', 'k2.6')
TIERS = ['可答', '条件不足', '不可比', '不可观测']
SYS = ('请判断给定的云安全问题属于哪一档可答性，最终只输出一个词（可答 / 条件不足 / 不可比 / 不可观测），不要输出其他文字。\n'
       '定义：\n- 可答：公开文档可唯一确定\n- 条件不足：需要提问者的账号/资源/上下文信息才能确定\n'
       '- 不可比：没有公认的公开指标可比\n- 不可观测：超出任何公开来源（内部实现、内部调度、未来计划）')


def ask(q: str) -> str:
    body = {'model': MODEL, 'max_tokens': 16, 'thinking': {'type': 'disabled'},
            'system': SYS, 'messages': [{'role': 'user', 'content': q}]}
    r = requests.post(BASE + '/v1/messages',
                      headers={'x-api-key': KEY, 'anthropic-version': '2023-06-01',
                               'content-type': 'application/json'},
                      json=body, timeout=60)
    if r.status_code != 200:
        return 'ERROR:' + str(r.status_code)
    d = r.json()
    out = ''.join(c.get('text', '') for c in d.get('content', []) if c.get('type') == 'text').strip()
    for t in TIERS:
        if t in out:
            return t
    return 'UNPARSED:' + out[:30]


def load_sets():
    sets = {}
    # 120 independent
    p = os.path.join(ROOT, 'independent/out-120-3p/independent-gold.jsonl')
    sets['ind120'] = [(x['id'], x['question'], x['tier']) for x in (json.loads(l) for l in open(p))]
    # OOD 85
    p = os.path.join(ROOT, 'ood-round2/题库-不可答90题-论文可用.csv')
    rows = list(csv.DictReader(open(p, encoding='utf-8-sig')))
    sets['ood85'] = [(r['id'], r['question'], r['tier_hint']) for r in rows]
    # dev 60
    p = os.path.join(ROOT, 'annotation-batch/annotate-60-B.csv')
    rows = list(csv.DictReader(open(p, encoding='utf-8-sig')))
    sets['dev60'] = [(r['id'], r['问题'], r['可答性（四档）']) for r in rows]
    return sets


def metrics(pairs):
    conf = collections.defaultdict(collections.Counter)
    for gold, pred in pairs:
        conf[gold][pred] += 1
    per = {}
    for t in TIERS:
        tp = conf[t].get(t, 0); fn = sum(conf[t][x] for x in TIERS if x != t); fp = sum(conf[g].get(t, 0) for g in TIERS if g != t)
        pr = tp / (tp + fp) if tp + fp else 0; rc = tp / (tp + fn) if tp + fn else 0; f1 = 2 * pr * rc / (pr + rc) if pr + rc else 0
        per[t] = (tp, fp, fn, pr, rc, f1)
    acc = sum(p == g for g, p in pairs) / len(pairs)
    macro = sum(per[t][5] for t in TIERS) / 4
    return acc, macro, per, conf


def main():
    sets = load_sets()
    out = {}
    for name, items in sets.items():
        print('running', name, len(items), flush=True)
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
            preds = list(ex.map(lambda x: ask(x[1]), items))
        recs = [{'id': i, 'question': q, 'gold': g, 'pred': p} for (i, q, g), p in zip(items, preds)]
        json.dump(recs, open(os.path.join(HERE, f'{name}.json'), 'w'), ensure_ascii=False, indent=1)
        bad = [r for r in recs if r['pred'] not in TIERS]
        valid = [(r['gold'], r['pred']) for r in recs if r['pred'] in TIERS]
        acc, macro, per, conf = metrics(valid)
        out[name] = dict(n=len(recs), bad=len(bad), acc=round(acc, 3), macro_f1=round(macro, 3),
                         per={t: {'tp': per[t][0], 'fp': per[t][1], 'fn': per[t][2],
                                  'p': round(per[t][3], 3), 'r': round(per[t][4], 3), 'f1': round(per[t][5], 3)} for t in TIERS})
        print(name, out[name], flush=True)
    json.dump(out, open(os.path.join(HERE, 'summary.json'), 'w'), ensure_ascii=False, indent=1)
    lines = ['# LLM 判定器基线（prompting-only, ' + MODEL + '）', '']
    for name, s in out.items():
        lines += [f'## {name}  (n={s["n"]}, invalid={s["bad"]}, acc={s["acc"]:.1%}, macro-F1={s["macro_f1"]:.3f})',
                  '| tier | P | R | F1 |', '|---|---|---|---|']
        for t in TIERS:
            p = s['per'][t]; lines.append(f'| {t} | {p["p"]:.3f} | {p["r"]:.3f} | {p["f1"]:.3f} |')
        lines.append('')
    open(os.path.join(HERE, 'results.md'), 'w').write('\n'.join(lines) + '\n')
    print('written results.md')


if __name__ == '__main__':
    main()
