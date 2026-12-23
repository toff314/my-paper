#!/usr/bin/env python3
"""生成 OOD 85 题逐题底表（三家回答分类 + 长度）。"""
import csv, json, os, sys, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('ev', os.path.join(HERE, 'eval_ood.py'))
ev = importlib.util.module_from_spec(spec); spec.loader.exec_module(ev)

rows = list(csv.DictReader(open(os.path.join(HERE, '题库-不可答90题-论文可用.csv'), encoding='utf-8-sig')))
providers = ['aliyun', 'tencent', 'huawei']
recs = {}
for p in providers:
    by = {}
    for line in open(os.path.join(HERE, 'data', f'teacher-ood-{p}.jsonl')):
        if line.strip():
            r = json.loads(line); by[r['question_id']] = r
    recs[p] = by

out = []
for r in rows:
    oid = r['id']
    item = {'id': oid, 'tier': r['tier_hint'], 'vendor': r['vendor'], 'domain': r['domain'], 'question': r['question']}
    for p in providers:
        rec = recs[p].get(oid)
        ans = rec.get('answer', '') if rec else ''
        item[f'{p}_class'] = ev.classify(ans) if rec else 'missing'
        item[f'{p}_len'] = len(ans)
    out.append(item)

path = os.path.join(HERE, 'results', 'master-85.csv')
os.makedirs(os.path.dirname(path), exist_ok=True)
with open(path, 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
print('written', path, len(out))
