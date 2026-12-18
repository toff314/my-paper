#!/usr/bin/env python3
"""检查 answer 里的关键数值/英文实体是否出现在 evidence_quote 里。

lint 只保证 quote 真实存在于页面，不保证 quote 支撑 answer。这里抓「答案里的数字
没出现在引用原文里」这类容易出错的组合（例如 answer 说 1095 天，quote 却是 730）。
用法: python3 check_answer_quote.py
"""
import glob
import json
import re

recs = [json.loads(ln) for f in sorted(glob.glob("annotated/*.jsonl")) for ln in open(f, encoding="utf-8") if ln.strip()]

num = re.compile(r"\d+(?:\.\d+)?")
flag = 0
for r in recs:
    a, q = r["answer"], r["evidence_quote"]
    a_nums = set(num.findall(a))
    q_nums = set(num.findall(q))
    # 纯 1-2 位数字（如「5 秒」「2 个」）在中文里容易被量词拆分，仍检查
    missing = sorted(n for n in a_nums if n not in q_nums)
    if missing:
        flag += 1
        print(f"{r['id']} [{r['vendor']}] answer 数值 {missing} 未出现在 quote")
        print(f"   A: {a[:120]}")
        print(f"   Q: {q[:160]}")
print(f"\n共 {len(recs)} 条，数值不一致嫌疑 {flag} 条")
