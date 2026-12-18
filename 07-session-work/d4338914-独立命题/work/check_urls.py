# -*- coding: utf-8 -*-
"""探测每条可答题的证据 URL 候选：HTTP 状态 + 关键词命中。"""
import concurrent.futures as cf
import re
import urllib.request
import urllib.error
import sys

sys.path.insert(0, ".")
from rows import ROWS

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}


def probe(url, kw):
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=15) as r:
            code = r.getcode()
            raw = r.read()
    except urllib.error.HTTPError as e:
        return url, e.code, False, 0
    except Exception as e:
        return url, f"ERR:{type(e).__name__}", False, 0
    try:
        html = raw.decode("utf-8", "ignore")
    except Exception:
        html = ""
    text = re.sub(r"<[^>]+>", " ", html)
    hit = kw.replace(" ", "") in text.replace(" ", "") if kw else None
    return url, code, hit, len(text)


tasks = []
for r in ROWS:
    if not r["urls"]:
        continue
    for u in r["urls"]:
        tasks.append((r["id"], u, r["kw"]))

with cf.ThreadPoolExecutor(max_workers=32) as ex:
    futs = [ex.submit(probe, u, kw) for _, u, kw in tasks]
    results = [f.result() for f in futs]

by_id = {}
for (rid, u, kw), (url, code, hit, n) in zip(tasks, results):
    by_id.setdefault(rid, []).append((u, code, hit, n))
    print(f"{rid} {code} kw={hit} len={n} {u}")

print("\n=== 需要人工处理（无 200 或无关键词命中） ===")
for rid, lst in by_id.items():
    ok = [x for x in lst if x[1] == 200 and x[2]]
    if not ok:
        print(rid, [(x[0], x[1], x[2]) for x in lst])
