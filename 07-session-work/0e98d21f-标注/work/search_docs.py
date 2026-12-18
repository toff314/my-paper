#!/usr/bin/env python3
"""用各云厂商站内文档搜索定位官方文档页面（playwright 渲染）。

用法:
  python3 search_docs.py <provider> "<query1>" "<query2>" ...
provider: aliyun | tencent | huawei | aws

输出: 每条查询的候选 (标题 | URL)，只保留该厂商官方文档域名。
"""
import sys
from urllib.parse import quote

from playwright.sync_api import sync_playwright

TEMPLATES = {
    "aliyun": ("https://help.aliyun.com/search?keyword={q}", "help.aliyun.com"),
    "tencent": ("https://cloud.tencent.com/document/search?q={q}", "cloud.tencent.com"),
    "huawei": ("https://support.huaweicloud.com/search.html?keyword={q}", "support.huaweicloud.com"),
    "aws": (
        "https://docs.aws.amazon.com/search/doc-search.html?searchPath=documentation&searchQuery={q}",
        "docs.aws.amazon.com",
    ),
}

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)


def main() -> int:
    provider = sys.argv[1]
    queries = sys.argv[2:]
    tpl, domain = TEMPLATES[provider]
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox", "--disable-blink-features=AutomationControlled"])
        ctx = b.new_context(user_agent=UA, locale="zh-CN", viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        for q in queries:
            url = tpl.format(q=quote(q))
            print("### " + q)
            try:
                pg.goto(url, wait_until="domcontentloaded", timeout=45000)
                pg.wait_for_timeout(3500)
                links = pg.eval_on_selector_all(
                    "a",
                    "els => els.map(e => [ (e.innerText||'').replace(/\\s+/g,' ').trim(), e.href ])",
                )
            except Exception as e:  # noqa: BLE001
                print("FAIL", e)
                continue
            seen = set()
            n = 0
            for text, href in links:
                if domain not in href or not text or len(text) < 4:
                    continue
                if href in seen:
                    continue
                seen.add(href)
                print(f"- {text[:80]} | {href}")
                n += 1
                if n >= 12:
                    break
            if n == 0:
                print("(no result)")
            print()
        b.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
