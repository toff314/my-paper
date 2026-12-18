# -*- coding: utf-8 -*-
"""对最终证据 URL 做分类探测：
- aliyun: 取 <title>，含「404错误页」判失效
- tencent: 用 HTTP 状态码，404 判失效
- aws: 页面正文包含核对关键词
- huawei: 与 gold-200 已核验 URL 集合比对
"""
import concurrent.futures as cf
import glob
import json
import re
import sys
import urllib.error
import urllib.request

sys.path.insert(0, ".")
from rows import ROWS

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}

GOLD = set()
for f in glob.glob("/home/yuanwu/cspm/.project/research/vecd/**/*.jsonl", recursive=True):
    try:
        for line in open(f, encoding="utf-8"):
            if '"evidence_url"' not in line:
                continue
            try:
                r = json.loads(line)
            except Exception:
                continue
            if r.get("evidence_url"):
                GOLD.add(r["evidence_url"].rstrip("/"))
    except Exception:
        pass


def get(url):
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.getcode(), r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return f"ERR:{type(e).__name__}", ""


def check(row):
    url = row["urls"][0]
    if "support.huaweicloud.com" in url:
        return row["id"], url, "huawei", url.rstrip("/") in GOLD, ""
    code, html = get(url)
    if "help.aliyun.com" in url:
        title = re.findall(r"<title>(.*?)</title>", html, re.S)
        title = title[0].strip() if title else ""
        ok = code == 200 and "404" not in title
        return row["id"], url, "aliyun", ok, title[:40]
    if "cloud.tencent.com" in url:
        return row["id"], url, "tencent", code == 200, str(code)
    if "docs.aws.amazon.com" in url:
        text = re.sub(r"<[^>]+>", " ", html)
        kw = row["kw"]
        ok = code == 200 and (kw.replace(" ", "") in text.replace(" ", "") if kw else False)
        return row["id"], url, "aws", ok, f"kw={kw}"
    return row["id"], url, "other", False, ""


rows = [r for r in ROWS if r["urls"]]
with cf.ThreadPoolExecutor(max_workers=24) as ex:
    res = list(ex.map(check, rows))

bad = [x for x in res if not x[3]]
for x in res:
    print(f"{'OK ' if x[3] else 'NG '} {x[0]} {x[2]:8} {x[1]}  {x[4]}")
print(f"\n合计 {len(res)} 条可答证据，失败 {len(bad)} 条")
for x in bad:
    print("  NG", x)
