"""双人标注一致性：Cohen's κ + 分歧清单。

输入：annotation-batch/annotate-40-A.csv（或附件）与 annotate-40-B.csv
输出：annotation-batch/kappa-report.md

三栏各算一次：
    冲突类型（七选一 + 无）
    可答性（四档）
    判定（对/错/存疑）
"""

import csv
import io
import os
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
BATCH = os.path.join(HERE, "annotation-batch")

CANON = {
    "冲突类型": {
        "无": "无", "无冲突": "无", "none": "无",
        "产品映射错误": "产品映射错误", "映射错误": "产品映射错误",
        "条件不同": "条件不同", "条件差异": "条件不同",
        "事实互斥": "事实互斥", "互斥": "事实互斥",
        "粒度不同": "粒度不同", "粒度差异": "粒度不同",
        "版本不同": "版本不同", "版本差异": "版本不同",
        "证据不足": "证据不足",
        "问题重解释": "问题重解释",
    },
    "可答性": {"可答": "可答", "条件不足": "条件不足", "不可比": "不可比", "不可观测": "不可观测"},
    "判定": {"对": "对", "正确": "对", "错": "错", "错误": "错", "存疑": "存疑", "不确定": "存疑"},
}

COLS = {
    "冲突类型": "冲突类型（七选一）",
    "可答性": "可答性（四档）",
    "判定": "你的判定（对/错/存疑）",
}


def load(path: str) -> dict[str, dict]:
    raw = open(path, "rb").read().decode("utf-8-sig")
    rows = list(csv.DictReader(io.StringIO(raw)))
    return {r["id"]: r for r in rows}


def norm(val: str, kind: str) -> str:
    v = (val or "").strip().replace(" ", "")
    table = CANON[kind]
    if v in table:
        return table[v]
    for k, target in table.items():
        if k in v:
            return target
    return v or "（空）"


def cohen_kappa(a: list[str], b: list[str]) -> tuple[float, float, float]:
    """返回 (κ, 观察一致率 Po, 期望一致率 Pe)。"""
    n = len(a)
    if n == 0:
        return 0.0, 0.0, 0.0
    po = sum(1 for x, y in zip(a, b) if x == y) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum((ca[k] / n) * (cb[k] / n) for k in set(a) | set(b))
    if pe >= 1:
        return 1.0, po, pe
    return (po - pe) / (1 - pe), po, pe


def interpret(k: float) -> str:
    if k >= 0.8:
        return "几乎完全一致（Landis & Koch: almost perfect）"
    if k >= 0.6:
        return "实质性一致（substantial）——**论文可报告**"
    if k >= 0.4:
        return "中等一致（moderate）——建议修订标注手册后重标"
    return "一致性偏低（fair/poor）——需重标"


def main() -> int:
    pa = os.environ.get("ANNOT_A") or os.path.join(BATCH, "annotate-40-A.csv")
    pb = os.environ.get("ANNOT_B") or os.path.join(BATCH, "annotate-40-B.csv")
    if not os.path.exists(pa) or not os.path.exists(pb):
        print(f"缺少标注文件：{pa} / {pb}", file=sys.stderr)
        return 2
    A, B = load(pa), load(pb)
    ids = sorted(set(A) & set(B))
    print(f"对齐 {len(ids)} 条（A {len(A)}，B {len(B)}）")

    out = ["# 双人标注一致性报告（40 条）", "",
           f"- 标注员 A：`{os.path.basename(pa)}`",
           f"- 标注员 B：`{os.path.basename(pb)}`",
           f"- 对齐条目：{len(ids)}", ""]

    summary = []
    for kind, col in COLS.items():
        a = [norm(A[i].get(col, ""), kind) for i in ids]
        b = [norm(B[i].get(col, ""), kind) for i in ids]
        k, po, pe = cohen_kappa(a, b)
        summary.append((kind, k, po, pe, a, b))
        out += [f"## {kind}", "",
                f"- **Cohen's κ = {k:.3f}**",
                f"- 观察一致率 Po = {po:.1%}（{sum(1 for x,y in zip(a,b) if x==y)}/{len(ids)}）",
                f"- 期望一致率 Pe = {pe:.1%}",
                f"- 解读：{interpret(k)}", ""]

    # 汇总表
    out += ["## 汇总", "", "| 维度 | κ | Po | 解读 |", "|---|---|---|---|"]
    for kind, k, po, pe, _, _ in summary:
        out.append(f"| {kind} | **{k:.3f}** | {po:.1%} | {interpret(k).split('（')[0]} |")
    out.append("")

    # 分歧清单
    out += ["## 分歧清单", ""]
    for kind, k, po, pe, a, b in summary:
        diffs = [(ids[i], a[i], b[i]) for i in range(len(ids)) if a[i] != b[i]]
        out += [f"### {kind}（{len(diffs)} 处分歧）", ""]
        if not diffs:
            out += ["无分歧。", ""]
            continue
        out += ["| id | A | B | 题目 |", "|---|---|---|---|"]
        for i, x, y in diffs:
            q = (A[i].get("问题") or "")[:38].replace("|", "\\|")
            out.append(f"| {i} | {x} | {y} | {q} |")
        out.append("")

    # 标签分布（看是否有系统性偏差）
    out += ["## 标签分布（检查系统性偏差）", ""]
    for kind, k, po, pe, a, b in summary:
        ca, cb = Counter(a), Counter(b)
        keys = sorted(set(ca) | set(cb))
        out += [f"**{kind}**", "", "| 标签 | A | B |", "|---|---|---|"]
        for kk in keys:
            out.append(f"| {kk} | {ca.get(kk,0)} | {cb.get(kk,0)} |")
        out.append("")

    text = "\n".join(out) + "\n"
    path = os.path.join(BATCH, "kappa-report.md")
    open(path, "w", encoding="utf-8").write(text)
    print(text[:2000])
    print(f"\n完整报告 → {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
