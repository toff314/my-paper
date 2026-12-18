"""自一致性分析：同题多次采样，答案到底稳不稳定。

字符级相似度只能作下限参考（同一结论换个说法，字符相似度就会掉到 0.3）。
更有判别力的三组指标：

    1. 引用集合 Jaccard —— 检索是否稳定（最硬：检索不稳，答案必不稳）
    2. 关键实体 Jaccard —— 讲的还是不是同一批对象/配置项
    3. 关键数字集合一致性 —— 端口号/天数/字节数这类硬事实是否每次都一样
    4. 答案长度变异系数 —— 长度剧烈波动通常意味着有时答得很浅

用法：python3 analyze_consistency.py --provider tencent
"""

import argparse
import glob
import itertools
import json
import os
import re
import statistics
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import selflearn as sl  # noqa: E402

NUM_RE = re.compile(r"\b\d{1,6}\b")


def load(provider: str) -> tuple[list[dict], list[dict]]:
    first = [json.loads(l) for l in open(os.path.join(HERE, f"teacher-v2-{provider}.jsonl"),
                                         encoding="utf-8") if l.strip()]
    rep_path = os.path.join(HERE, f"teacher-v2-repeat-{provider}.jsonl")
    reps = [json.loads(l) for l in open(rep_path, encoding="utf-8") if l.strip()] \
        if os.path.exists(rep_path) else []
    return [r for r in first if r.get("ok")], [r for r in reps if r.get("ok")]


def urls(rec: dict) -> set[str]:
    return {x.get("url") for x in (rec.get("references") or []) if x.get("url")}


def keys(rec: dict) -> set[str]:
    return set(sl.extract_entities(rec.get("answer") or ""))


def nums(rec: dict) -> set[str]:
    return set(NUM_RE.findall(rec.get("answer") or ""))


def jac(a: set, b: set) -> float:
    return len(a & b) / len(a | b) if (a | b) else 0.0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--provider", required=True, choices=["aliyun", "tencent", "huawei"])
    ap.add_argument("--out", default=None)
    args = ap.parse_args(argv)

    first, reps = load(args.provider)
    by_q = defaultdict(list)
    for r in first:
        by_q[r["question_id"]].append(r)
    for r in reps:
        by_q[r["question_id"]].append(r)

    out = args.out or os.path.join(HERE, f"consistency-{args.provider}.md")
    rows, summary = [], []
    for qid, recs in sorted(by_q.items()):
        if len(recs) < 2:
            continue
        u_pairs = [jac(urls(a), urls(b)) for a, b in itertools.combinations(recs, 2)]
        k_pairs = [jac(keys(a), keys(b)) for a, b in itertools.combinations(recs, 2)]
        n_pairs = [jac(nums(a), nums(b)) for a, b in itertools.combinations(recs, 2)]
        lens = [len(r.get("answer") or "") for r in recs]
        cv = statistics.stdev(lens) / statistics.mean(lens) if len(lens) > 1 and statistics.mean(lens) else 0
        row = {
            "qid": qid, "type": recs[0].get("type"), "n": len(recs),
            "url_jac": round(statistics.mean(u_pairs), 3) if u_pairs else 0,
            "entity_jac": round(statistics.mean(k_pairs), 3) if k_pairs else 0,
            "num_jac": round(statistics.mean(n_pairs), 3) if n_pairs else 0,
            "len_cv": round(cv, 3),
            "lens": lens,
        }
        rows.append(row)

    def avg(key):
        vals = [r[key] for r in rows]
        return round(statistics.mean(vals), 3) if vals else 0

    lines = [f"# 自一致性分析｜{args.provider}", "",
             f"- 有重复采样的题：{len(rows)}（每題 {min((r['n'] for r in rows), default=0)}–{max((r['n'] for r in rows), default=0)} 次）",
             "", "## 总体（均值）", "",
             "| 指标 | 值 | 含义 |", "|---|---|---|",
             f"| 引用集合 Jaccard | **{avg('url_jac')}** | 检索是否稳定（最硬）|",
             f"| 关键实体 Jaccard | **{avg('entity_jac')}** | 讨论对象是否一致 |",
             f"| 关键数字 Jaccard | **{avg('num_jac')}** | 硬事实（端口/天数）是否一致 |",
             f"| 答案长度 CV | {avg('len_cv')} | 长度波动（>0.3 视为不稳）|",
             "", "## 分题明细", "",
             "| 题 | 类型 | 次数 | 引用Jaccard | 实体Jaccard | 数字Jaccard | 长度CV |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['qid']} | {r['type']} | {r['n']} | {r['url_jac']} | {r['entity_jac']} "
                     f"| {r['num_jac']} | {r['len_cv']} |")

    # 分档
    stable = [r for r in rows if r["entity_jac"] >= 0.5]
    unstable = [r for r in rows if r["entity_jac"] < 0.3]
    lines += ["", "## 分档", "",
              f"- 实体一致（Jaccard ≥ 0.5）：**{len(stable)}** 题 → 可用于评测",
              f"- 实体高度不一致（< 0.3）：**{len(unstable)}** 题 → 应剔除或标注为不可靠",
              f"- 中间带：{len(rows) - len(stable) - len(unstable)} 题"]
    if unstable:
        lines += ["", "高度不一致的题：", ""]
        for r in unstable[:15]:
            lines.append(f"- {r['qid']}（实体 {r['entity_jac']}｜引用 {r['url_jac']}｜长度 {r['lens']}）")

    text = "\n".join(lines) + "\n"
    open(out, "w", encoding="utf-8").write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
