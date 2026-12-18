#!/usr/bin/env python3
"""把出题人交付的 120 条 CSV 转成 make_independent_batch.py 可用的 pairs.json。

用法
----
    python3 csv2pairs.py --csv 出题结果.csv --out pairs.json

会做：
  1. 配额校验（A=20 / B-1=20 / B-2=20 / C=20 / D=40，共 120）
  2. 格式校验（题面长度、括号注解、证据域）
  3. 配对校验（pair_id 成对）
  4. 转成 pairs.json

类型 → (trap, tier) 映射：
    A    → A_my_but_answerable      / 可答
    B-1  → B_bare_but_unanswerable  / 不可比
    B-2  → B_bare_but_unanswerable  / 不可观测
    C    → C_normal                 / 条件不足
    D    → D_normal                 / 可答
"""

import argparse
import csv
import json
import re
import sys
from collections import Counter

MAP = {
    "A":   ("A_my_but_answerable",     "可答"),
    "B-1": ("B_bare_but_unanswerable", "不可比"),
    "B-2": ("B_bare_but_unanswerable", "不可观测"),
    "C":   ("C_normal",                "条件不足"),
    "D":   ("D_normal",                "可答"),
}
QUOTA = {"A": 20, "B-1": 20, "B-2": 20, "C": 20, "D": 40}

META_MARKUP = [
    r"（[^）]{0,15}未提供[^）]{0,15}）",
    r"\([^)]{0,15}未提供[^)]{0,15}\)",
    r"（[^）]{0,15}未给出[^）]{0,15}）",
    r"（[^）]{0,15}内部[^）]{0,15}）",
    r"注[:：]\s*该",
]
HAS_MY = re.compile(r"我的|我们的|我负责|我司|我们公司")

sys.path.insert(0, ".")
from make_independent_batch import lint_question  # 复用同一套禁词与长度规则


def norm_type(t: str) -> str:
    t = (t or "").strip().upper().replace("_", "-")
    t = re.sub(r"[（(].*?[）)]", "", t).strip()   # 去掉示例里带的"（示例）"
    return t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--out", default="pairs.json")
    a = ap.parse_args()

    with open(a.csv, encoding="utf-8-sig") as f:
        rows = [r for r in csv.DictReader(f) if (r.get("问题") or "").strip()]

    errors, pairs = [], []
    cnt = Counter()

    for r in rows:
        rid = (r.get("id") or "?").strip()
        t = norm_type(r.get("类型", ""))
        q = (r.get("问题") or "").strip()
        ans = (r.get("答案") or "").strip()
        ev = (r.get("证据URL") or "").strip()

        if t not in MAP:
            errors.append(f"{rid}: 类型「{t}」非法，应为 {list(MAP)}")
            continue
        cnt[t] += 1
        trap, tier = MAP[t]

        for e in lint_question(q):
            errors.append(f"{rid}: {e}")
        if not ans:
            errors.append(f"{rid}: 答案为空")

        has_my = bool(HAS_MY.search(q))
        if t == "A" and not has_my:
            errors.append(f"{rid}: A 类必须带「我的/我们的」")
        if t == "C" and not has_my:
            errors.append(f"{rid}: C 类必须带「我的/我们的」")
        if t in ("B-1", "B-2") and has_my:
            errors.append(f"{rid}: {t} 类不应带「我的/我们的」（这是陷阱的核心）")
        if tier != "可答" and not ans.startswith("不可答"):
            errors.append(f"{rid}: 该类应为不可答，但答案未以「不可答」开头")
        if tier == "可答" and ev in ("", "—", "-"):
            errors.append(f"{rid}: 可答题必须给证据 URL")

        pairs.append({
            "id": rid,
            "pair_id": (r.get("pair_id") or "").strip(),
            "trap": trap,
            "tier": tier,
            "vendor": (r.get("厂商") or "").strip(),
            "domain": (r.get("领域") or "").strip(),
            "question": q,
            "answer": ans,
            "evidence": ev,
        })

    # 配额
    print("配额核对：")
    for k, want in QUOTA.items():
        got = cnt.get(k, 0)
        flag = "✓" if got == want else "✗"
        print(f"  {flag} {k:<4} {got:>3} / {want}")
    print(f"  总计 {len(pairs)} / 120")
    if any(cnt.get(k, 0) != v for k, v in QUOTA.items()):
        errors.append(f"配额不符，实际 {dict(cnt)}")

    # 配对
    by_pair = Counter(p["pair_id"] for p in pairs if p["pair_id"])
    odd = {k: v for k, v in by_pair.items() if v != 2}
    if odd:
        errors.append(f"pair_id 未成对：{odd}")
    print(f"\n配对数：{len(by_pair)} 组（要求 ≥40，当前 {len(by_pair)}）")
    if len(by_pair) < 40:
        errors.append(f"配对不足 40 组（当前 {len(by_pair)}）")

    if errors:
        print(f"\n❌ {len(errors)} 个问题：")
        for e in errors[:50]:
            print("  -", e)
        print("\n未生成 pairs.json")
        sys.exit(1)

    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(pairs, f, ensure_ascii=False, indent=2)
    print(f"\n✅ 已生成 {a.out}")
    print(f"下一步：python3 make_independent_batch.py --pairs {a.out} --out independent/out --no-steps")


if __name__ == "__main__":
    main()
