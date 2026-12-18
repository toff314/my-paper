"""首轮 vs 追问轮对比：追问是否把知识边界往外推。

指标：
1. 覆盖率与有效率：多少题派生出追问、追问轮多少成功
2. 答案规模变化：长度、引用数、实体数
3. 追问类型分布（证据缺口 / 条件展开 / 实体定义）
4. **跨厂商引用变化**：追问是否让教师引用更多竞品文档（边界外推的直接证据）
5. 增量信息：追问轮出现、首轮没有的引用文档数
"""

import argparse
import glob
import json
import os
import re
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))

VENDOR_DOMAINS = {
    "aliyun": ("help.aliyun.com", "www.aliyun.com"),
    "tencent": ("cloud.tencent.com",),
    "huawei": ("support.huaweicloud.com", "www.huaweicloud.com", "bbs.huaweicloud.com", "intl.huaweicloud.com"),
}


def load(path: str) -> list[dict]:
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def urls(rec: dict) -> set[str]:
    return {r.get("url") for r in (rec.get("references") or []) if r.get("url")}


def domain_of(url: str) -> str:
    m = re.match(r"https?://([^/]+)/", url or "")
    return m.group(1) if m else ""


def own_domain(provider: str, url: str) -> bool:
    d = domain_of(url)
    return any(d.endswith(x) for x in VENDOR_DOMAINS.get(provider, ()))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=os.path.join(HERE, "followup-results.md"))
    args = parser.parse_args()

    lines = ["# 深度追问一层：首轮 vs 追问轮", "",
             "> 数据由 `followup_depth.py` 产出；本表由 `analyze_followup.py` 自动生成。", ""]

    # 1. 总览
    lines += ["## 1. 覆盖与有效", "",
              "| provider | 首轮题数 | 派生追问 | 追问成功 | 首轮无答案跳过 |",
              "|---|---|---|---|---|"]
    per_provider = {}
    for provider in ("aliyun", "tencent", "huawei"):
        r1 = load(os.path.join(HERE, f"teacher-v2-{provider}.jsonl"))
        fu = load(os.path.join(HERE, f"teacher-v2-followup-{provider}.jsonl"))
        derived = [r for r in fu if not r.get("skipped")]
        ok = [r for r in derived if r.get("ok")]
        skipped = [r for r in fu if r.get("skipped")]
        per_provider[provider] = (r1, fu, derived, ok)
        lines.append(f"| {provider} | {len(r1)} | {len(derived)} | {len(ok)} | {len(skipped)} |")

    # 2. 规模变化
    lines += ["", "## 2. 答案规模变化（首轮 → 追问轮，均值）", "",
              "| provider | 长度 | 引用数 | 实体数 |", "|---|---|---|---|"]
    for provider, (r1, fu, derived, ok) in per_provider.items():
        if not ok:
            lines.append(f"| {provider} | - | - | - |")
            continue
        l1 = sum(r.get("round1_answer_chars", 0) for r in ok) / len(ok)
        l2 = sum(len(r.get("answer") or "") for r in ok) / len(ok)
        c1 = sum(r.get("round1_refs", 0) for r in ok) / len(ok)
        c2 = sum(len(r.get("references") or []) for r in ok) / len(ok)
        e1 = sum(r.get("round1_entities", 0) for r in ok) / len(ok)
        e2 = sum(r.get("entities_total", 0) for r in ok) / len(ok)
        lines.append(f"| {provider} | {l1:.0f} → {l2:.0f} | {c1:.1f} → {c2:.1f} "
                     f"| {e1:.0f} → {e2:.0f} |")

    # 3. 追问类型
    lines += ["", "## 3. 追问类型分布", "",
              "| provider | 证据缺口 | 条件展开 | 实体定义 |", "|---|---|---|---|"]
    for provider, (_, _, derived, _) in per_provider.items():
        cnt = defaultdict(int)
        for r in derived:
            cnt[r.get("basis", "?")] += 1
        lines.append(f"| {provider} | {cnt.get('证据缺口', 0)} | {cnt.get('条件展开', 0)} "
                     f"| {cnt.get('实体定义', 0)} |")

    # 4. 跨厂商引用变化（边界外推的直接证据）
    lines += ["", "## 4. 跨厂商引用：首轮 vs 追问轮", "",
              "| provider | 首轮自有域名占比 | 追问轮自有域名占比 | 追问轮新增引用文档数 |",
              "|---|---|---|---|"]
    for provider, (r1, fu, derived, ok) in per_provider.items():
        if not ok:
            lines.append(f"| {provider} | - | - | - |")
            continue
        r1_by_id = {r["question_id"]: r for r in r1}
        own1 = tot1 = own2 = tot2 = new_docs = 0
        for r in ok:
            base = r1_by_id.get(r["question_id"], {})
            u1, u2 = urls(base), urls(r)
            for u in u1:
                tot1 += 1
                own1 += own_domain(provider, u)
            for u in u2:
                tot2 += 1
                own2 += own_domain(provider, u)
            new_docs += len(u2 - u1)
        p1 = f"{own1/tot1*100:.0f}%" if tot1 else "-"
        p2 = f"{own2/tot2*100:.0f}%" if tot2 else "-"
        lines.append(f"| {provider} | {p1} | {p2} | {new_docs} |")

    # 5. 逐题样例（每题一行，便于人工抽检）
    lines += ["", "## 5. 逐题抽样（前 12 条）", "",
              "| provider | 题 | 类型 | 追问基于 | 首轮字/引 | 追问字/引 |",
              "|---|---|---|---|---|---|"]
    shown = 0
    for provider, (_, _, derived, ok) in per_provider.items():
        for r in ok:
            if shown >= 12:
                break
            lines.append(f"| {provider} | {r['question_id']} | {r.get('type')} "
                         f"| {r.get('basis')} | {r.get('round1_answer_chars')}字/"
                         f"{r.get('round1_refs')}引 | {len(r.get('answer') or '')}字/"
                         f"{len(r.get('references') or [])}引 |")
            shown += 1

    text = "\n".join(lines) + "\n"
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
