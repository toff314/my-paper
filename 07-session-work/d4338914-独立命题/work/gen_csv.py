# -*- coding: utf-8 -*-
"""生成交付 CSV，并打印配额/厂商/领域统计。"""
import collections
import csv
import sys

sys.path.insert(0, ".")
from rows import ROWS

OUT = "/home/yuanwu/cspm/.project/research/vecd/experiments/independent/出题结果-120条.csv"
HEADER = ["id", "pair_id", "类型", "领域", "厂商", "问题", "答案", "证据URL", "备注"]
TYPE_OUT = {"A": "A", "B-1": "B-1", "B-2": "B-2", "C": "C", "D": "D"}

with open(OUT, "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
    w.writerow(HEADER)
    for r in ROWS:
        ev = r["urls"][0] if r["urls"] else "—"
        w.writerow([r["id"], r["pair"], TYPE_OUT[r["type"]], r["domain"], r["vendor"],
                    r["q"], r["a"], ev, r["note"]])

print("rows:", len(ROWS))
print("types:", dict(collections.Counter(r["type"] for r in ROWS)))
print("domains:", dict(collections.Counter(r["domain"] for r in ROWS)))
print("vendors:", dict(collections.Counter(r["vendor"] for r in ROWS)))
pairs = collections.Counter(r["pair"] for r in ROWS if r["pair"])
print("pairs:", len(pairs), "bad:", {k: v for k, v in pairs.items() if v != 2})
bad_len = [(r["id"], len(r["q"])) for r in ROWS if not 12 <= len(r["q"]) <= 120]
print("题干长度异常:", bad_len)
print("written:", OUT)
