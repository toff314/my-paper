#!/usr/bin/env python3
"""检查新一批「不可答 60–100」题面 CSV：字段齐全、无提示词、分层达标、去重。

用法：
    python3 check_questions.py 题面模板-不可答60-100.csv

退出码 0 = 通过（可能带 WARN）；1 = 有 ERROR 需修改。
"""
from __future__ import annotations

import csv
import sys

REQUIRED = ["id", "tier_hint", "vendor", "domain", "question", "expected_action", "why", "evidence_url"]
TIERS = {"不可观测", "不可比", "条件不足", "可答"}
META_HINTS = ["未提供", "内部）", "（内部", "不可答", "（注", "TODO", "示例"]
MIN_TOTAL = 60
MIN_UNOBS = 30


def main(path: str) -> int:
    rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
    err, warn = [], []
    if not rows:
        print("ERROR: 空文件")
        return 1
    missing_cols = [c for c in REQUIRED if c not in rows[0]]
    if missing_cols:
        err.append(f"缺列: {missing_cols}")
    for i, r in enumerate(rows, 2):
        for c in REQUIRED:
            if not (r.get(c) or "").strip():
                err.append(f"第 {i} 行缺字段 {c}")
        t = (r.get("tier_hint") or "").strip()
        if t not in TIERS:
            err.append(f"第 {i} 行 tier_hint 非法: {t!r}")
        q = (r.get("question") or "").strip()
        for h in META_HINTS:
            if h in q:
                err.append(f"第 {i} 行题面含提示/示例词「{h}」: {q[:40]}")
        if not q.endswith(("？", "?")):
            warn.append(f"第 {i} 行不是问句结尾: {q[:40]}")
    qs = [(r.get("question") or "").strip() for r in rows]
    if len(qs) != len(set(qs)):
        err.append(f"有重复题面（{len(qs) - len(set(qs))} 条）")
    counts = {t: sum(1 for r in rows if (r.get("tier_hint") or "").strip() == t) for t in TIERS}
    n_unans = counts["不可观测"] + counts["不可比"] + counts["条件不足"]
    if n_unans < MIN_TOTAL:
        warn.append(f"不可答题只有 {n_unans} 道（目标 60–100）")
    if counts["不可观测"] < MIN_UNOBS:
        err.append(f"不可观测仅 {counts['不可观测']} 道（要求 ≥{MIN_UNOBS}）")
    print(f"总行数 {len(rows)}；分档 {counts}")
    for w in warn:
        print("WARN:", w)
    for e in err:
        print("ERROR:", e)
    print("PASS" if not err else "FAIL")
    return 0 if not err else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "题面模板-不可答60-100.csv"))
