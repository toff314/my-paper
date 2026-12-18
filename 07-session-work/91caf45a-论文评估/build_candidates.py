"""把检索结果聚合成查重候选池：按 VECD 概念覆盖度分档，供人工逐篇比对。"""

import glob
import json
import os
import re
import sys

CONCEPTS = {
    "MT多教师": r"multi-?teacher|multiple teachers|teacher-student|multi-expert distillation",
    "蒸馏": r"distill",
    "黑盒": r"black-?box|api-only|proprietary (?:llm|model)|closed-source model",
    "声明级": r"claim-level|atomic claim|claim[- ]based|claim graph|claim extraction",
    "证据约束": r"evidence[- ](?:constrained|grounded|gated|aware|verif|support)|grounded verification",
    "版本/时间": r"version[- ]aware|temporal|time[- ]sensitive|outdated|evolving document|knowledge cut-?off|stale",
    "冲突": r"conflict|contradict|disagree",
    "可靠性路由": r"reliability|router|routing|confidence estimat|calibrat",
    "融合/集成": r"ensemble|fusion|aggregat|blend|mixture[- ]of[- ]agents|voting",
    "云安全": r"cloud security|posture management|cspm|multi-?cloud",
    "拒答": r"abstain|abstention|selective prediction|refuse to answer",
    "RAG": r"retrieval[- ]augmented|\brag\b",
}


def load_all(search_dir: str) -> list[dict]:
    hits: dict[str, dict] = {}
    for path in sorted(glob.glob(os.path.join(search_dir, "*.json"))):
        payload = json.load(open(path, encoding="utf-8"))
        for hit in payload.get("hits", []):
            key = re.sub(r"[^a-z0-9]+", "", (hit.get("title") or "").lower())
            if not key:
                continue
            prev = hits.get(key)
            if prev is None or (hit.get("citations") or 0) > (prev.get("citations") or 0):
                hit["_query"] = payload["query"]
                hits[key] = hit
    return list(hits.values())


def score_concepts(hit: dict) -> list[str]:
    text = f"{hit.get('title','')} {hit.get('abstract','')}".lower()
    return [name for name, pattern in CONCEPTS.items() if re.search(pattern, text)]


def main(search_dir: str, out_path: str, min_concepts: int = 3) -> None:
    hits = load_all(search_dir)
    scored = []
    for hit in hits:
        names = score_concepts(hit)
        if len(names) >= min_concepts:
            scored.append((len(names), names, hit))
    scored.sort(key=lambda x: (-x[0], -(x[2].get("citations") or 0)))

    lines = [f"# 查重候选池（概念覆盖 ≥{min_concepts}，共 {len(scored)}/{len(hits)} 篇）", ""]
    for count, names, hit in scored:
        abstract = (hit.get("abstract") or "").strip()
        if len(abstract) > 700:
            abstract = abstract[:700] + "…"
        lines.extend([
            f"## [{count}] {hit.get('title')}",
            f"- venue: {hit.get('venue') or '-'}｜year: {(hit.get('publishedAt') or '-')[:4]}"
            f"｜citations: {hit.get('citations')}｜source: {hit.get('source')}:{hit.get('externalId')}",
            f"- url: {hit.get('url')}",
            f"- concepts: {', '.join(names)}",
            f"- query: {hit.get('_query')}",
            "",
            abstract,
            "",
        ])
    open(out_path, "w", encoding="utf-8").write("\n".join(lines))
    print(f"候选池 {len(scored)} 篇（总 {len(hits)} 篇）-> {out_path}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 3)
