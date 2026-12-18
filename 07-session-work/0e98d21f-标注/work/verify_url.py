#!/usr/bin/env python3
"""交叉校验：每条记录的 evidence_url 必须等于其证据页首行 URL；
并统计 vendor/domain 分布。用法: python3 verify_url.py
"""
import glob
import json
import os

recs = []
for f in sorted(glob.glob("annotated/*.jsonl")):
    for ln in open(f, encoding="utf-8"):
        if ln.strip():
            recs.append(json.loads(ln))

pages = {}
for p in glob.glob("pages_*/K-*.txt"):
    rid = os.path.basename(p)[:-4]
    first = open(p, encoding="utf-8").readline().strip()
    pages.setdefault(rid, []).append((p, first.replace("URL: ", "").strip()))


def norm(u: str) -> str:
    return u.rstrip("/").replace("http://", "https://")


bad = 0
for r in recs:
    rid = r["id"]
    cands = pages.get(rid, [])
    if not cands:
        print("MISSING PAGE", rid)
        bad += 1
        continue
    if not any(norm(u) == norm(r["evidence_url"]) for _, u in cands):
        print(f"URL MISMATCH {rid}: record={r['evidence_url']}")
        for p, u in cands:
            print(f"    page {p}: {u}")
        bad += 1

print(f"\n记录 {len(recs)}，URL 一致性问题 {bad}")
if len(pages) > len(recs):
    extra = sorted(set(pages) - {r["id"] for r in recs})
    print("多余页面:", extra)

print("\nvendor × domain 分布:")
tab = {}
for r in recs:
    tab.setdefault(r["vendor"], {}).setdefault(r["security_domain"], 0)
    tab[r["vendor"]][r["security_domain"]] += 1
doms = ["身份与权限", "对象存储公共访问", "日志与审计", "加密与密钥", "网络与端口"]
print("| vendor | " + " | ".join(doms) + " | 合计 |")
for v, d in tab.items():
    row = [str(d.get(x, 0)) for x in doms]
    print(f"| {v} | " + " | ".join(row) + f" | {sum(d.values())} |")

print("\nconflict_type 分布:")
ct = {}
for r in recs:
    ct[r["conflict_type"]] = ct.get(r["conflict_type"], 0) + 1
print(ct)
