#!/usr/bin/env python3
"""抓取官方文档页面正文文本。

用法:
  python3 fetch_page.py <out_dir> <url> [<url> ...]
输出: <out_dir>/<sha1(url)>.txt  正文纯文本（换行保留段落）
"""
import hashlib
import os
import re
import sys

BLOCK_TAGS = r"(?:p|div|li|tr|h1|h2|h3|h4|h5|br|td|th)"


def clean_html(html: str) -> str:
    html = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", html)
    html = re.sub(r"(?i)</?(p|div|li|tr|h[1-6]|br|td|th|section|article)[^>]*>", "\n", html)
    text = re.sub(r"(?s)<[^>]+>", " ", html)
    import html as h

    text = h.unescape(text)
    text = text.replace("\u00a0", " ")
    lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in text.split("\n")]
    lines = [ln for ln in lines if ln]
    return "\n".join(lines)


def fetch_http(url: str) -> str:
    import requests

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    }
    r = requests.get(url, headers=headers, timeout=30)
    r.raise_for_status()
    r.encoding = r.apparent_encoding if not r.encoding or r.encoding.lower() == "iso-8859-1" else r.encoding
    return r.text


def fetch_browser(url: str) -> str:
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox", "--disable-blink-features=AutomationControlled"])
        ctx = b.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            locale="zh-CN",
            viewport={"width": 1440, "height": 900},
        )
        pg = ctx.new_page()
        pg.goto(url, wait_until="domcontentloaded", timeout=60000)
        # EdgeOne 安全验证需要时间通过
        for _ in range(30):
            if "Security Verification" in pg.title() or pg.title().strip() == "":
                pg.wait_for_timeout(1000)
            else:
                break
        pg.wait_for_timeout(1500)
        html = pg.content()
        b.close()
        return html


def main() -> int:
    out_dir, urls = sys.argv[1], sys.argv[2:]
    os.makedirs(out_dir, exist_ok=True)
    for url in urls:
        key = hashlib.sha1(url.encode()).hexdigest()[:16]
        path = os.path.join(out_dir, key + ".txt")
        try:
            html = fetch_http(url)
            text = clean_html(html)
            if len(text) < 400 or "Security Verification" in text:
                html = fetch_browser(url)
                text = clean_html(html)
            with open(path, "w", encoding="utf-8") as f:
                f.write("URL: " + url + "\n\n" + text)
            status = "OK" if len(text) > 400 else "THIN"
            print(f"{status}\t{len(text)}\t{url}\t{path}")
        except Exception as e:  # noqa: BLE001
            print(f"FAIL\t0\t{url}\t{type(e).__name__}: {e}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
