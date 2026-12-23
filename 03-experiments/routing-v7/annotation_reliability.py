#!/usr/bin/env python3
"""计算独立命题集 120 条的三位标注员在最终档位与 C/M/O 三维上的可靠性。"""
import csv, json, collections, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
IND = os.path.join(ROOT, 'independent')
files = {
    'annotator_A': os.path.join(IND, 'out-120/independent-annotate-A-annotatorA.csv'),
    'annotator_B': os.path.join(IND, 'out-120/independent-annotate-B-steps-yuanwu.csv'),
    'annotator_C': os.path.join(IND, 'out-120-3p/independent-annotate-C-final.csv'),
}
def load(f):
    rows = list(csv.DictReader(open(f, encoding='utf-8-sig'))); ks = list(rows[0].keys())
    return {r['id']: [r[ks[5]], r[ks[6]], r[ks[7]], r[ks[8]]] for r in rows}
D = {k: load(f) for k, f in files.items()}
ids = sorted(D['annotator_A'])
def fleiss(col):
    n = len(ids); r = len(D); cats = sorted({D[k][i][col] for k in D for i in ids})
    counts = [[sum(D[k][i][col] == c for k in D) for c in cats] for i in ids]
    P = [sum(x*(x-1) for x in row)/(r*(r-1)) for row in counts]
    pj = [sum(row[j] for row in counts)/(n*r) for j in range(len(cats))]
    Pbar = sum(P)/n; Pe = sum(p*p for p in pj)
    return (Pbar-Pe)/(1-Pe) if Pe < 1 else 1.0
def pairwise(col):
    out = {}
    for a, b in [('annotator_A','annotator_B'), ('annotator_A','annotator_C'), ('annotator_B','annotator_C')]:
        out[f'{a}__{b}'] = round(sum(D[a][i][col] == D[b][i][col] for i in ids)/len(ids), 3)
    return out
res = {}
for col, name in [(0,'C'),(1,'M'),(2,'O'),(3,'tier')]:
    res[name] = {'fleiss_kappa': round(fleiss(col),3), 'pairwise_agreement': pairwise(col),
                 'all_agree': sum(len({D[k][i][col] for k in D}) == 1 for i in ids)}
# 条件一致性：M 仅在双方均为 有/无 的单元格；O 仅在 需要/不需要
for col, name, valid in [(1,'M',{'有','无'}), (2,'O',{'需要','不需要'})]:
    pair = {}
    for a,b in [('annotator_A','annotator_B'),('annotator_A','annotator_C'),('annotator_B','annotator_C')]:
        pairs=[(D[a][i][col], D[b][i][col]) for i in ids if D[a][i][col] in valid and D[b][i][col] in valid]
        pair[f'{a}__{b}'] = {'n': len(pairs), 'agree': sum(x==y for x,y in pairs),
                             'agreement': round(sum(x==y for x,y in pairs)/len(pairs),3) if pairs else None}
    res[name+'_conditional'] = pair
json.dump(res, open(os.path.join(HERE,'annotation-reliability.json'),'w'), ensure_ascii=False, indent=1)
lines=['# 多维标注可靠性（独立命题集 120 条）','', '| 维度 | Fleiss κ | 全一致题数 | 两两一致率 |','|---|---:|---:|---|']
for name in ['C','M','O','tier']:
    r=res[name]; pa=r['pairwise_agreement']
    lines.append(f"| {name} | {r['fleiss_kappa']:.3f} | {r['all_agree']}/120 | {min(pa.values()):.3f}–{max(pa.values()):.3f} |")
lines += ['', '## 条件一致率（排除“不适用”）','', '| 维度/标注员对 | n | 一致 | 一致率 |','|---|---:|---:|---:|']
for name in ['M_conditional','O_conditional']:
    for k,v in res[name].items():
        lines.append(f"| {name} {k} | {v['n']} | {v['agree']} | {v['agreement']:.3f} |")
open(os.path.join(HERE,'annotation-reliability.md'),'w').write('\n'.join(lines)+'\n')
print('\n'.join(lines))
