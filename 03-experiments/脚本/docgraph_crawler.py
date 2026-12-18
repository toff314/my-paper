"""文档链接图爬虫：只存 URL / 标题 / 锚文本 / 出链，不保存正文。

设计目标（对应 knowledge-graph-design.md §4）：
    用最小成本把官方文档站的**结构**抓下来，作为"关键词→文档"概率图谱的骨架。

硬约束（合规）：
- 只爬白名单官方文档域；
- 遵守 robots.txt（Disallow 的路径跳过）；
- 单域内请求间隔 >= delay 秒；
- 每个域抓取 URL 数上限、最大深度上限；
- **不保存正文**，只保存 <title> 与 <a> 的 href + 锚文本。

输出：
    doclinks-<vendor>.jsonl  每行一篇：{url, title, anchors, links, depth, fetched_at}
    visited-<vendor>.txt     已访问 URL（断点续跑用）

用法：
    python3 docgraph_crawler.py --vendor aliyun --seeds https://help.aliyun.com/ --max-urls 50 --depth 2
    python3 docgraph_crawler.py --vendor tencent --strategy dfs --max-urls 50
"""

import argparse
import json
import os
import re
import time
from collections import deque
from datetime import datetime
from urllib.parse import urljoin, urlparse, urldefrag
from urllib.robotparser import RobotFileParser

import requests

HERE = os.path.dirname(os.path.abspath(__file__))

# 每个厂商的种子页与允许的域
VENDOR_SITES = {
    "aliyun": {
        "seeds": ["https://help.aliyun.com/"],
        "domains": ["help.aliyun.com"],
    },
    "tencent": {
        "seeds": ["https://cloud.tencent.com/document/product/436"],
        "domains": ["cloud.tencent.com"],
    },
    "huawei": {
        "seeds": ["https://support.huaweicloud.com/"],
        "domains": ["support.huaweicloud.com"],
    },
}

_TITLE_RE = re.compile(r"(?is)<title[^>]*>(.*?)</title>")
_A_RE = re.compile(r'(?is)<a\s[^>]*href=["\']([^"\']+)["\'][^>]*>(.*?)</a>')
_TAG_RE = re.compile(r"(?s)<[^>]+>")

# 明显不是文档的路径/后缀，直接跳过
_SKIP_EXT = (".png", ".jpg", ".jpeg", ".gif", ".svg", ".css", ".js", ".zip",
             ".pdf", ".mp4", ".ico", ".woff", ".woff2", ".ttf")


def clean_text(html: str, limit: int = 120) -> str:
    text = _TAG_RE.sub(" ", html or "")
    text = re.sub(r"\s+", " ", text).strip()
    return text[:limit]


def extract(html: str, base_url: str):
    """抽取标题与出链。返回 (title, [(url, anchor_text)])。"""
    m = _TITLE_RE.search(html)
    title = clean_text(m.group(1), 200) if m else ""
    links = []
    for href, inner in _A_RE.findall(html):
        href = (href or "").strip()
        if not href or href.startswith(("#", "javascript:", "mailto:", "tel:")):
            continue
        absolute, _ = urldefrag(urljoin(base_url, href))
        if absolute.lower().endswith(_SKIP_EXT):
            continue
        links.append((absolute, clean_text(inner)))
    return title, links


def same_site(url: str, domains: list[str]) -> bool:
    host = urlparse(url).netloc.lower()
    return any(host == d or host.endswith("." + d) for d in domains)


def load_robots(session: requests.Session, seed: str) -> RobotFileParser:
    parser = RobotFileParser()
    robots_url = f"{urlparse(seed).scheme}://{urlparse(seed).netloc}/robots.txt"
    try:
        resp = session.get(robots_url, timeout=15)
        parser.parse(resp.text.splitlines() if resp.status_code == 200 else [])
    except Exception:  # noqa: BLE001 - robots 拿不到就按允许处理，但会限速
        parser.parse([])
    return parser


def crawl(vendor: str, seeds: list[str], strategy: str, max_urls: int,
          max_depth: int, delay: float) -> None:
    site = VENDOR_SITES[vendor]
    domains = site["domains"]
    session = requests.Session()
    session.headers["User-Agent"] = "cspm-vecd-research/1.0 (doc-link graph; contact: research@example.com)"
    robots = load_robots(session, seeds[0])

    visited_path = os.path.join(HERE, f"visited-{vendor}.txt")
    seen: set[str] = set()
    if os.path.exists(visited_path):
        with open(visited_path, encoding="utf-8") as f:
            seen = {line.strip() for line in f if line.strip()}

    front = deque((url, 0) for url in seeds)
    out_path = os.path.join(HERE, f"doclinks-{vendor}.jsonl")
    fetched = skipped_robots = failed = 0

    with open(out_path, "a", encoding="utf-8") as out, \
            open(visited_path, "a", encoding="utf-8") as visited:
        while front and fetched < max_urls:
            url, depth = front.popleft() if strategy == "bfs" else front.pop()
            if url in seen or depth > max_depth or not same_site(url, domains):
                continue
            seen.add(url)
            if not robots.can_fetch(session.headers["User-Agent"], url):
                skipped_robots += 1
                continue
            try:
                resp = session.get(url, timeout=25)
                resp.raise_for_status()
            except Exception as exc:  # noqa: BLE001 - 单页失败不中断
                failed += 1
                print(f"  失败 {url[:80]} {type(exc).__name__}", flush=True)
                time.sleep(delay)
                continue
            content_type = resp.headers.get("Content-Type", "")
            if "html" not in content_type:
                time.sleep(delay)
                continue
            title, links = extract(resp.text, url)
            record = {
                "url": url,
                "vendor": vendor,
                "title": title,
                "depth": depth,
                "links": [u for u, _ in links][:80],
                "anchors": [{"url": u, "text": t} for u, t in links[:80] if t],
                "fetched_at": datetime.now().isoformat(timespec="seconds"),
            }
            out.write(json.dumps(record, ensure_ascii=False) + "\n")
            out.flush()
            visited.write(url + "\n")
            visited.flush()
            fetched += 1
            print(f"[{vendor}] {fetched:>4} d={depth} {title[:50] or '(no title)'} "
                  f"links={len(links)}", flush=True)
            for link, _ in links:
                if link not in seen:
                    front.append((link, depth + 1))
            time.sleep(delay)

    print(f"\n[{vendor}] 抓取 {fetched} 页｜robots 拦截 {skipped_robots}｜失败 {failed}"
          f"｜队列剩余 {len(front)}｜输出 {out_path}", flush=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="文档链接图爬虫（只存 URL/标题/锚文本）")
    parser.add_argument("--vendor", required=True, choices=sorted(VENDOR_SITES))
    parser.add_argument("--seeds", nargs="*", default=None, help="种子 URL（默认取内置）")
    parser.add_argument("--strategy", choices=["bfs", "dfs"], default="bfs",
                        help="bfs=广度，dfs=深度")
    parser.add_argument("--max-urls", type=int, default=50, help="本次最多抓多少页")
    parser.add_argument("--depth", type=int, default=2, help="最大跳数")
    parser.add_argument("--delay", type=float, default=1.5, help="同域请求间隔秒")
    args = parser.parse_args(argv)
    seeds = args.seeds or VENDOR_SITES[args.vendor]["seeds"]
    crawl(args.vendor, seeds, args.strategy, args.max_urls, args.depth, args.delay)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
