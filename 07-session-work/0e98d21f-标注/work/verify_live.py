#!/usr/bin/env python3
"""20% 抽检：重新联网抓取 evidence_url，确认 evidence_quote 仍是页面逐字子串（规范 §7.4 第 1、2 项）。

用法: python3 verify_live.py [id1 id2 ...]
不带参数时按每云 5 条固定抽样（覆盖 5 个安全域）。
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch_many import clean_html, http  # noqa: E402
from fetch_page import fetch_browser  # noqa: E402
from lint import norm  # noqa: E402

SAMPLE = [
    "K-001", "K-006", "K-011", "K-018", "K-023",
    "K-026", "K-031", "K-037", "K-043", "K-049",
    "K-051", "K-056", "K-062", "K-068", "K-074",
    "K-076", "K-082", "K-087", "K-093", "K-099",
]

recs = {json.loads(l)["id"]: json.loads(l) for f in glob.glob("annotated/*.jsonl") for l in open(f, encoding="utf-8") if l.strip()}
ids = sys.argv[1:] or SAMPLE
bad = 0
for rid in ids:
    r = recs[rid]
    url, quote = r["evidence_url"], r["evidence_quote"]
    try:
        text = clean_html(http(url))
    except Exception as e:  # noqa: BLE001
        text = f"HTTPFAIL {e}"
    if len(text) < 500 or "Security Verification" in text:
        try:
            text = clean_html(fetch_browser(url))
        except Exception as e:  # noqa: BLE001
            text = f"BROWSERFAIL {e}"
    ok = norm(quote) in norm(text)
    if not ok:
        bad += 1
    print(f"{'OK  ' if ok else 'FAIL'} {rid} len={len(text)} {url}", flush=True)
    if not ok:
        print(f"      quote: {quote[:120]}", flush=True)
print(f"\nchecked {len(ids)}  problems {bad}")
