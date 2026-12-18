#!/usr/bin/env python3
"""并发抓取官方文档正文。输入文件每行 "ID URL"。

用法: python3 fetch_many.py <id_url_file> <out_dir> [workers]
输出: <out_dir>/<ID>.txt（含 URL 首行），以及 <out_dir>/_status.tsv
华为云等被 WAF 挑战的站点自动回退到 playwright 渲染（串行）。
"""
import concurrent.futures as cf
import os
import socket
import sys

import requests

# docs.aws.amazon.com 等站点只解析到 AAAA，本机无 IPv6 时会被挂死；强制 IPv4
_orig_gai = socket.getaddrinfo


def _gai(host, port, family=0, type=0, proto=0, flags=0):  # noqa: A002
    return _orig_gai(host, port, socket.AF_INET, type, proto, flags)


socket.getaddrinfo = _gai

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch_page import clean_html, fetch_browser  # noqa: E402

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)


def http(url: str) -> str:
    r = requests.get(
        url,
        headers={"User-Agent": UA, "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8"},
        timeout=30,
    )
    r.raise_for_status()
    if not r.encoding or r.encoding.lower() == "iso-8859-1":
        r.encoding = r.apparent_encoding
    return r.text


HTTP_ONLY = False


def one(item: tuple[str, str]) -> tuple[str, str, int]:
    rid, url = item
    try:
        text = clean_html(http(url))
    except Exception as e:  # noqa: BLE001
        text = f"HTTPFAIL {type(e).__name__}: {e}"
    if (len(text) < 500 or "Security Verification" in text) and not HTTP_ONLY:
        try:
            text = clean_html(fetch_browser(url))
        except Exception as e:  # noqa: BLE001
            text += f"\nBROWSERFAIL {type(e).__name__}: {e}"
    return rid, url, text


def main() -> int:
    global HTTP_ONLY
    src, out = sys.argv[1], sys.argv[2]
    workers = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    HTTP_ONLY = "--http-only" in sys.argv
    os.makedirs(out, exist_ok=True)
    items = []
    for ln in open(src, encoding="utf-8"):
        parts = ln.split()
        if len(parts) >= 2:
            p = os.path.join(out, parts[0] + ".txt")
            if "--resume" in sys.argv and os.path.exists(p) and os.path.getsize(p) > 600:
                continue
            items.append((parts[0], parts[1]))
    status = []
    with cf.ThreadPoolExecutor(workers) as ex:
        for rid, url, text in ex.map(one, items):
            with open(os.path.join(out, rid + ".txt"), "w", encoding="utf-8") as f:
                f.write("URL: " + url + "\n\n" + text)
            st = "OK" if len(text) > 500 else "THIN"
            status.append(f"{st}\t{rid}\t{len(text)}\t{url}")
            print(f"{st}\t{rid}\t{len(text)}\t{url}", flush=True)
    with open(os.path.join(out, "_status.tsv"), "w", encoding="utf-8") as f:
        f.write("\n".join(status) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
