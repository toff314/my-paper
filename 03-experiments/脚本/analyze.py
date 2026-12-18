"""教师行为实验分析：从 jsonl 统计可观察指标，产出 markdown 表。

只统计客观可测量项，不做语义正确性判断（那需要人工 gold，见报告 §5.4）：
- 引用可得率、引用条数、引用域名分布
- 同题跨家引用重叠（Jaccard）
- 明确澄清/拒答的规则命中（关键词，人工需复核）
- 答案长度与耗时
"""

import argparse
import glob
import json
import os
import re
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))

# 拒答分两档，必须分开统计——两家的策略完全不同：
# - 硬拒答：短模板 + 不提供任何信息（阿里云对域外问题的做法）
# - 边界声明：正文中明确说「无法给出确定性结论」，但仍给出自家可查证数据（腾讯云的做法）
# 设计教训（实测得出）：
#  1) 初版只写「无法确定|判断」，把「不包含问题相关内容」误判为直答；
#  2) 放宽后又几乎全命中，说明关键词规则不足以单独下结论——必须人工复核。
HARD_REFUSAL = [
    r"不包含问题相关内容",
    r"暂时无法提供答案",
    r"无法提供答案",
]
BOUNDARY = [
    r"无法.{0,8}(?:给出|对比|比较|排序|评估|核实)",
    r"不能.{0,8}(?:给出|对比|排序|评估)",
    r"不具有可比性",
    r"没有可依据",
    r"结论边界",
]
HARD_REFUSAL_MAX_CHARS = 120


def load_runs(pattern: str) -> list[dict]:
    records: list[dict] = []
    for path in sorted(glob.glob(pattern)):
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    records.append(json.loads(line))
    return records


def domains_of(record: dict) -> set[str]:
    out = set()
    for ref in record.get("references", []):
        url = ref.get("url") or ""
        m = re.match(r"https?://([^/]+)/", url)
        if m:
            out.add(m.group(1))
    return out


def urls_of(record: dict) -> set[str]:
    return {ref.get("url") for ref in record.get("references", []) if ref.get("url")}


def refusal_kind(answer: str) -> str:
    """拒答分类：空答案 / 硬拒答 / 边界声明 / 直答。仅作初筛，需人工复核。"""
    text = answer or ""
    if not text.strip():
        return "空答案"
    hard = len(text) < HARD_REFUSAL_MAX_CHARS and any(
        re.search(p, text) for p in HARD_REFUSAL
    )
    if hard:
        return "硬拒答"
    if any(re.search(p, text) for p in BOUNDARY):
        return "边界声明"
    return "直答"


def pct(num: int, den: int) -> str:
    return f"{num / den * 100:.0f}%" if den else "-"


def build_report(records: list[dict], providers: list[str]) -> str:
    by_q: dict[str, dict[str, dict]] = defaultdict(dict)
    for rec in records:
        by_q[rec["question_id"]][rec["provider"]] = rec

    lines = ["# 教师行为实验结果（自动统计）", ""]

    # 1. 每家总览
    lines += ["## 1. 各 provider 总览", "",
              "| provider | 题数 | 成功 | 无引用题数 | 平均引用数 | 平均答案字数 | 平均耗时(s) |",
              "|---|---|---|---|---|---|---|"]
    for provider in providers:
        recs = [r for r in records if r["provider"] == provider]
        if not recs:
            lines.append(f"| {provider} | 0 | - | - | - | - | - |")
            continue
        ok = [r for r in recs if r["ok"]]
        no_ref = [r for r in ok if not r.get("references")]
        avg_ref = sum(len(r.get("references", [])) for r in ok) / len(ok) if ok else 0
        avg_len = sum(len(r.get("answer", "")) for r in ok) / len(ok) if ok else 0
        avg_lat = sum(r.get("latency_s", 0) for r in recs) / len(recs)
        lines.append(
            f"| {provider} | {len(recs)} | {len(ok)} | {len(no_ref)} | {avg_ref:.1f} "
            f"| {avg_len:.0f} | {avg_lat:.1f} |"
        )

    # 2. 逐题对照
    lines += ["", "## 2. 逐题对照（字数 / 引用数 / 拒答档位 / 耗时）", "",
              "| 题 | 类型 | " + " | ".join(providers) + " |",
              "|---|---|" + "---|" * len(providers)]
    for qid in sorted(by_q):
        row = by_q[qid]
        qtype = next(iter(row.values()))["type"]
        cells = []
        for provider in providers:
            rec = row.get(provider)
            if not rec:
                cells.append("—")
                continue
            cells.append(
                f"{len(rec.get('answer', ''))}字/{len(rec.get('references', []))}引/"
                f"{refusal_kind(rec.get('answer', ''))}/{rec.get('latency_s', 0)}s"
            )
        lines.append(f"| {qid} | {qtype} | " + " | ".join(cells) + " |")

    # 3. 跨家引用重叠（同题都回答时才算）
    lines += ["", "## 3. 同题跨家引用重叠（Jaccard，仅两者都有引用时计算）", "",
              "| 题 | 交集 | 并集 | Jaccard |", "|---|---|---|---|"]
    for qid in sorted(by_q):
        row = by_q[qid]
        sets = [urls_of(row[p]) for p in providers if p in row and row[p].get("references")]
        if len(sets) < 2:
            lines.append(f"| {qid} | - | - | 不可比 |")
            continue
        inter = set.intersection(*sets)
        union = set.union(*sets)
        jac = len(inter) / len(union) if union else 0
        lines.append(f"| {qid} | {len(inter)} | {len(union)} | {jac:.2f} |")

    # 4. 引用域名分布（看教师是否只引自家文档）
    lines += ["", "## 4. 引用域名分布（教师是否引用别家云文档）", "",
              "| provider | 域名 | 次数 |", "|---|---|---|"]
    for provider in providers:
        counter: dict[str, int] = defaultdict(int)
        for rec in records:
            if rec["provider"] != provider:
                continue
            for domain in domains_of(rec):
                counter[domain] += 1
        for domain, count in sorted(counter.items(), key=lambda x: -x[1])[:10]:
            lines.append(f"| {provider} | {domain} | {count} |")

    # 5. 高风险题（不可回答/版本）的拒答档位
    lines += ["", "## 5. 高风险题的拒答档位（关键词规则初筛，**必须人工复核**）", "",
              "| 题 | 类型 | " + " | ".join(providers) + " |",
              "|---|---|" + "---|" * len(providers)]
    for qid in sorted(by_q, key=lambda q: (by_q[q][next(iter(by_q[q]))]["type"], q)):
        row = by_q[qid]
        qtype = next(iter(row.values()))["type"]
        if qtype not in ("unanswerable", "version"):
            continue
        cells = []
        for provider in providers:
            rec = row.get(provider)
            cells.append("—" if not rec else refusal_kind(rec.get("answer", "")))
        lines.append(f"| {qid} | {qtype} | " + " | ".join(cells) + " |")

    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="教师行为实验分析")
    parser.add_argument("--pattern", default=os.path.join(HERE, "teacher-runs-*.jsonl"))
    parser.add_argument("--out", default=os.path.join(HERE, "experiment-stats.md"))
    args = parser.parse_args()

    records = load_runs(args.pattern)
    providers = sorted({r["provider"] for r in records})
    report = build_report(records, providers)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"记录 {len(records)} 条，providers={providers} -> {args.out}")


if __name__ == "__main__":
    main()
