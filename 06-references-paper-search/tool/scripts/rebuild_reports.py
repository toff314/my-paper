"""从 output/daily/*.json 重建日报 md/html 与落地页 index.html（不重新抓取）。

用法：python -m scripts.rebuild_reports [YYYY-MM-DD ...]
不带日期时重建全部日报。
"""
import json
import os
import sys

from src.config import load_config, resolve_path
from src.models import Paper
from src.report import (
    generate_index,
    write_daily_html,
    write_daily_md,
    write_highlight,
)
from src.summarize import summarize


def paper_from_dict(d: dict) -> Paper:
    return Paper(
        source=d["source"],
        external_id=d["externalId"],
        title=d["title"],
        authors=d.get("authors", []),
        abstract=d.get("abstract", ""),
        url=d.get("url", ""),
        categories=d.get("categories", []),
        published_at=d.get("publishedAt"),
        links=d.get("links", []),
        upvotes=d.get("upvotes", 0),
        matched_keywords=d.get("matchedKeywords", []),
        signals=d.get("signals", {}),
        signal_score=d.get("signalScore", 0),
    )


def rebuild(cfg: dict, dates: list[str] | None = None) -> list[str]:
    daily_dir = resolve_path(cfg, "daily_dir")
    papers_dir = resolve_path(cfg, "papers_dir")
    threshold = cfg["signal"]["threshold"]
    weather_thresholds = cfg.get("weather")

    available = sorted(
        name[: -len(".json")]
        for name in os.listdir(daily_dir)
        if name.endswith(".json")
    )
    targets = [d for d in (dates or available) if d in available]

    for date in targets:
        with open(os.path.join(daily_dir, f"{date}.json"), encoding="utf-8") as f:
            papers = [paper_from_dict(d) for d in json.load(f)]
        if not papers:
            continue  # 空报告不产出日报
        stats = summarize([p.to_dict() for p in papers], threshold, weather_thresholds)
        write_daily_md(daily_dir, date, papers, stats)
        write_daily_html(daily_dir, date, papers, stats)
        for paper in papers:
            if paper.signal_score >= threshold:
                write_highlight(papers_dir, paper, threshold)

    generate_index(os.path.dirname(daily_dir), weather_thresholds)
    return targets


def main() -> int:
    cfg = load_config()
    dates = sys.argv[1:] or None
    rebuilt = rebuild(cfg, dates)
    print(f"重建 {len(rebuilt)} 份日报: {', '.join(rebuilt) or '无'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
