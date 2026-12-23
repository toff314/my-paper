#!/usr/bin/env python3
"""组合状态路由的风险—覆盖曲线。"""
import os, json, csv, math
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TIERS = ['可答', '条件不足', '不可比', '不可观测']

def load_sets():
    out = {}
    out['ind120'] = [{'id': x['id'], 'gold_tier': x['tier']} for x in
                     (json.loads(l) for l in open(os.path.join(ROOT, 'independent/out-120-3p/independent-gold.jsonl')))]
    rows = list(csv.DictReader(open(os.path.join(ROOT, 'ood-round2/题库-不可答90题-论文可用.csv'), encoding='utf-8-sig')))
    out['ood85'] = [{'id': r['id'], 'gold_tier': r['tier_hint']} for r in rows]
    rows = list(csv.DictReader(open(os.path.join(ROOT, 'annotation-batch/annotate-60-B.csv'), encoding='utf-8-sig')))
    out['dev60'] = [{'id': r['id'], 'gold_tier': r['可答性（四档）']} for r in rows]
    return out

def main():
    sets = load_sets()
    models = ['k2.6', 'kimi-for-coding', 'k3.2-flash']
    taus = [0.0, 0.6, 0.7, 0.8, 0.85, 0.9, 0.95, 0.99]
    out = {}
    for ds in ['dev60', 'ind120', 'ood85']:
        items = sets[ds]
        for m in models:
            p = os.path.join(HERE, f'{m}_{ds}_v4.json')
            if not os.path.exists(p): continue
            recs = {x['id']: x for x in json.load(open(p))}
            ans = [x for x in items if x['gold_tier'] == '可答']
            un = [x for x in items if x['gold_tier'] != '可答']
            pts = []
            for t in taus:
                def answered(x):
                    r = recs.get(x['id'], {})
                    return r.get('pred_tier') == '可答' and float(r.get('confidence', 0)) >= t
                cov = sum(answered(x) for x in ans) / len(ans) if ans else 0
                leak = sum(answered(x) for x in un) / len(un) if un else 0
                pts.append({'tau': t, 'coverage': round(cov,4), 'unsafe_route': round(leak,4),
                            'n_answerable': len(ans), 'n_unanswerable': len(un)})
            out[f'{ds}:{m}'] = pts
    json.dump(out, open(os.path.join(HERE, 'risk-coverage.json'), 'w'), ensure_ascii=False, indent=1)
    lines = ['# 风险—覆盖曲线（组合状态路由）', '']
    for k, pts in out.items():
        lines += [f'## {k}', '', '| τ | 可答覆盖 | unsafe route |', '|---:|---:|---:|']
        for p in pts:
            lines.append(f"| {p['tau']} | {p['coverage']:.3f} | {p['unsafe_route']:.3f} |")
        lines.append('')
    open(os.path.join(HERE, 'risk-coverage.md'), 'w').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))

if __name__ == '__main__':
    main()
