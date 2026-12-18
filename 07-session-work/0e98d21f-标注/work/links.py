#!/usr/bin/env python3
"""列出页面内锚点（标题 | URL），可选正则过滤标题/URL。

用法: python3 links.py <url> [regex]
"""
import re
import sys

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)


def main() -> int:
    url = sys.argv[1]
    pat = sys.argv[2] if len(sys.argv) > 2 else ""
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox", "--disable-blink-features=AutomationControlled"])
        ctx = b.new_context(user_agent=UA, locale="zh-CN", viewport={"width": 1440, "height": 900})
        pg = ctx.new_page()
        pg.goto(url, wait_until="domcontentloaded", timeout=60000)
        for _ in range(30):
            if "Security Verification" in pg.title() or pg.title().strip() == "":
                pg.wait_for_timeout(1000)
            else:
                break
        pg.wait_for_timeout(2000)
        print("TITLE:", pg.title())
        links = pg.eval_on_selector_all(
            "a", "els => els.map(e => [ (e.innerText||'').replace(/\\s+/g,' ').trim(), e.href ])"
        )
        b.close()
    seen = set()
    n = 0
    for text, href in links:
        if not href or not text:
            continue
        if pat and not re.search(pat, text + " " + href):
            continue
        if href in seen:
            continue
        seen.add(href)
        print(f"- {text[:90]} | {href}")
        n += 1
        if n >= 120:
            break
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
