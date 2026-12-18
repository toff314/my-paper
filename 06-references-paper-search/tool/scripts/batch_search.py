"""批量检索：按 query 文件逐条检索并落盘，供论文查重与选题调研使用。

用法：
    python3 scripts/batch_search.py queries.txt
    python3 scripts/batch_search.py queries.txt --limit 30 --source arxiv,openalex

queries.txt 每行一个检索式，空行与 # 开头的行跳过。
所有检索共享同一个 HttpClient，源请求间隔由它统一保证（arXiv >= 3s）。
"""

import argparse
import os
import sys
from datetime import date as date_type

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.config import load_config  # noqa: E402
from src.http import HttpClient  # noqa: E402
from src.search import (  # noqa: E402
    default_sources,
    out_dir_of,
    run_search,
    write_search_result,
)


def read_queries(path: str) -> list[str]:
    """读取检索式列表，保持顺序去重。"""
    queries: list[str] = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            text = line.strip()
            if text and not text.startswith("#") and text not in queries:
                queries.append(text)
    return queries


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="批量论文检索（查重/选题调研）")
    parser.add_argument("queries", help="检索式文件，每行一条")
    parser.add_argument("--source", default=None, help="检索源，逗号分隔（默认取配置）")
    parser.add_argument("--limit", type=int, default=30, help="每条返回上限（默认 30）")
    args = parser.parse_args(argv)

    cfg = load_config()
    today = date_type.today().isoformat()
    sources = ([s.strip() for s in args.source.split(",") if s.strip()]
               if args.source else default_sources(cfg))
    client = HttpClient(
        email=cfg["contact_email"],
        interval_seconds=cfg["http"]["interval_seconds"],
        timeout_seconds=cfg["http"]["timeout_seconds"],
    )
    out_dir = out_dir_of(cfg)

    queries = read_queries(args.queries)
    print(f"共 {len(queries)} 条检索式，源：{', '.join(sources)}")
    failed: list[str] = []
    for idx, query in enumerate(queries, 1):
        # 单条失败（arXiv 偶发 ReadTimeout / 限流）不拖垮整批：记下继续
        try:
            hits = run_search(cfg, client, query, sources, args.limit)
        except Exception as exc:  # noqa: BLE001 - 批量任务要拿住所有异常
            failed.append(query)
            print(f"[{idx}/{len(queries)}] 失败｜{query}")
            print(f"            {type(exc).__name__}: {exc}")
            continue
        json_path, _ = write_search_result(query, hits, sources, out_dir, today)
        top = hits[0].title if hits else "（无命中）"
        print(f"[{idx}/{len(queries)}] {len(hits):>2} 篇｜{query}\n            top: {top}")
        print(f"            -> {json_path}")
    if failed:
        print(f"\n共 {len(failed)} 条失败（可重跑该文件，已成功条目会覆盖）：")
        for query in failed:
            print(f"  - {query}")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
