#!/usr/bin/env python3
"""从 state-eval.json / e2e-*.json / predictions-per-item.jsonl 生成论文表格文本。"""
import os, json, collections
HERE = os.path.dirname(os.path.abspath(__file__))
TIERS = ['可答', '条件不足', '不可比', '不可观测']

def main():
    state = json.load(open(os.path.join(HERE, 'state-eval.json')))
    lines = ['# 自动生成表格（routing-v7）', '']
    # confusion matrices from predictions-per-item
    rows = [json.loads(l) for l in open(os.path.join(HERE, 'predictions-per-item.jsonl'))]
    for ds in ['ind120', 'ood85']:
        lines += [f'## {ds} 混淆矩阵', '']
        methods = [k for k in rows[0] if k not in ('dataset', 'id', 'question', 'gold_tier')]
        for m in methods:
            if m not in state['state_metrics'].get(ds, {}): continue
            cm = collections.Counter((r['gold_tier'], r[m]) for r in rows if r['dataset'] == ds)
            lines += [f'### {m}', '', '| gold \\ pred | 可答 | 条件不足 | 不可比 | 不可观测 |', '|---|---:|---:|---:|---:|']
            for g in TIERS:
                lines.append('| ' + g + ' | ' + ' | '.join(str(cm.get((g, p), 0)) for p in TIERS) + ' |')
            lines.append('')
    # e2e tables
    for ds in ['ind120', 'ood85']:
        p = os.path.join(HERE, f'e2e-{ds}.json')
        if not os.path.exists(p): continue
        e = json.load(open(p))
        lines += [f'## {ds} 端到端动作', '', '| 方法 | action acc | unsafe route | over-refusal | selected direct |', '|---|---:|---:|---:|---:|']
        for m, r in e['methods'].items():
            lines.append(f"| {m} | {r['action_acc']:.3f} | {r['unsafe_route']}/{r['n_unanswerable']} ({r['unsafe_route_rate']:.3f}) | {r['over_refusal']}/{r['n_answerable']} ({r['over_refusal_rate']:.3f}) | {r.get('ood_selected_direct','—')} |")
        lines.append('')
    open(os.path.join(HERE, 'auto-tables.md'), 'w').write('\n'.join(lines) + '\n')
    print('written auto-tables.md')

if __name__ == '__main__':
    main()
