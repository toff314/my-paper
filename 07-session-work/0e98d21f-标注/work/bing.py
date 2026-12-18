#!/usr/bin/env python3
"""用 Bing 检索并打印标题+链接，用于定位官方文档页面。

用法: python3 bing.py "query1" "query2" ...
"""
import html
import re
import sys

import requests

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)


def search(q: str, count: int = 8) -> list[tuple[str, str]]:
    r = requests.get(
        "https://www.bing.com/search",
        params={"q": q, "count": count, "setlang": "zh-CN", "mkt": "zh-CN"},
        headers={"User-Agent": UA, "Accept-Language": "zh-CN,zh;q=0.9"},
        timeout=25,
    )
    r.raise_for_status()
    s = r.text
    out = []
    for block in re.findall(r'(?s)<li class="b_algo".*?</li>', s):
        m = re.search(r'(?s)<h2>\s*<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', block)
        if not m:
            continue
        url = html.unescape(m.group(1))
        title = re.sub(r"(?s)<[^>]+>", "", m.group(2))
        out.append((html.unescape(title).strip(), url))
    return out


def main() -> int:
    for q in sys.argv[1:]:
        print("### " + q)
        try:
            res = search(q)
        except Exception as e:  # noqa: BLE001
            print("FAIL", e)
            continue
        if not res:
            print("(no result)")
        for t, u in res:
            print(f"- {t} | {u}")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
