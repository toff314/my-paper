"""对比人工提问结果 vs 程序采集结果，判定「静默空答案」是真是假。

输入：verify/huawei-silent-all.csv（人工填好最后一列）
输出：verify/silent-verdict.md

判定逻辑（这是整个验证的核心）：
    对照组（程序有答案）人工也应有答案 → 若仍空，说明账号/程序有问题，整批数据存疑
    空答案组人工仍空 → 真静默，§4.4 成立
    空答案组人工有答案 → 程序导致的假空，§4.4 必须推翻
"""

import csv
import io
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "verify", "huawei-silent-all.csv")
OUT = os.path.join(HERE, "verify", "silent-verdict.md")

VERDICT_COL = "你的人工结果"


def g(row: dict, prefix: str) -> str:
    for k, v in row.items():
        if k and k.startswith(prefix):
            return (v or "").strip()
    return ""


def norm(v: str) -> str:
    v = v.strip().lower()
    if not v:
        return "未填"
    if "空" in v or "无" in v or "没" in v:
        return "空"
    if "报错" in v or "错" in v and "答" not in v:
        return "报错"
    if "有" in v or "答" in v:
        return "有答案"
    return v


def main() -> int:
    if not os.path.exists(CSV):
        print(f"缺少 {CSV}", file=sys.stderr)
        return 2
    rows = list(csv.DictReader(io.StringIO(open(CSV, "rb").read().decode("utf-8-sig"))))
    filled = [r for r in rows if norm(g(r, VERDICT_COL)) != "未填"]
    if not filled:
        print("还没填任何结果。请在 CSV 的「你的人工结果」列填写：空 / 有答案 / 报错")
        return 1

    by_group = defaultdict(list)
    for r in filled:
        by_group[g(r, "分组")].append(r)

    L = ["# 华为云「静默空答案」验证结果", "",
         f"- 已填 {len(filled)} / {len(rows)} 条", ""]

    ctrl = by_group.get("C 对照", [])
    ctrl_ok = [r for r in ctrl if norm(g(r, VERDICT_COL)) == "有答案"]
    ctrl_empty = [r for r in ctrl if norm(g(r, VERDICT_COL)) == "空"]

    L += ["## 1. 对照组（程序有答案，人工也应有答案）", "",
          f"- 已问 {len(ctrl)} 条，人工有答案 **{len(ctrl_ok)}** 条，人工仍空 **{len(ctrl_empty)}** 条", ""]
    for r in ctrl:
        L.append(f"  - {g(r,'题号')}：程序 {g(r,'程序结果')} → 人工 {norm(g(r,VERDICT_COL))}")
    if ctrl and len(ctrl_empty) > len(ctrl_ok):
        L.append("\n> ⚠️ **对照组多数仍空 → 账号或程序有问题，本批验证无效，需先修复采集链路**")

    # 空答案组
    for grp in ("A 题库", "B gold"):
        rs = by_group.get(grp, [])
        if not rs:
            continue
        still_empty = [r for r in rs if norm(g(r, VERDICT_COL)) == "空"]
        has_ans = [r for r in rs if norm(g(r, VERDICT_COL)) == "有答案"]
        err = [r for r in rs if norm(g(r, VERDICT_COL)) == "报错"]
        rate = len(still_empty) / len(rs) * 100 if rs else 0
        L += ["", f"## {grp}（程序结果为空）", "",
              f"- 已验证 {len(rs)} 条：人工仍空 **{len(still_empty)}**（{rate:.0f}%）、"
              f"人工有答案 **{len(has_ans)}**、报错 {len(err)}", ""]
        if has_ans:
            L.append("  **人工问出了答案的题（说明程序曾误判为空）：**")
            for r in has_ans[:12]:
                L.append(f"  - {g(r,'题号')}｜{g(r,'问题原文')[:50]}")
        if still_empty:
            L.append("  **人工也空（真静默）：**")
            for r in still_empty[:12]:
                L.append(f"  - {g(r,'题号')}｜{g(r,'问题原文')[:50]}")

    # 总结论
    all_empty_grp = [r for grp in ("A 题库", "B gold") for r in by_group.get(grp, [])]
    total = len(all_empty_grp)
    still = sum(1 for r in all_empty_grp if norm(g(r, VERDICT_COL)) == "空")
    got = sum(1 for r in all_empty_grp if norm(g(r, VERDICT_COL)) == "有答案")
    L += ["", "## 3. 结论", ""]
    if not all_empty_grp:
        L.append("空答案组尚未验证。")
    else:
        rate = still / total * 100
        L.append(f"程序判空的 {total} 条中，人工复核仍空 **{still} 条（{rate:.0f}%）**，"
                 f"人工问出答案 {got} 条。")
        if rate >= 0.9:
            L.append("\n**§4.4「静默空答案」成立**：该行为在人工网页提问下同样出现，不是程序假象，可直接写入论文。")
        elif rate >= 0.6:
            L.append("\n**部分成立**：多数仍是静默，但有相当比例是程序误判。"
                     "论文应改为「静默空答案约占 X%，另有 Y% 为采集链路误判」，并说明改进方式。")
        else:
            L.append("\n**§4.4 必须推翻**：多数「空答案」是程序导致的，不是教师行为。"
                     "需要重写该节，并复查其他基于空答案的结论（可用性差异、域外策略分类）。")

    text = "\n".join(L) + "\n"
    open(OUT, "w", encoding="utf-8").write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
