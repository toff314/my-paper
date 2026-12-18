#!/usr/bin/env python3
"""定向抓取：只抓 fact 类 8 题实际引用过的 124 个 URL。

与 fetch_docs.py 的区别：URL 来源是「题目相关」而非「全量排序」，
因此每道题都有对应文档在池里，检索才有意义。

用法：
    python3 fetch_fact_docs.py
"""

import json
import os
import re
import time
import urllib.request
from collections import defaultdict

import fetch_docs as F   # 复用 robots/fetch/extract/pseudo 逻辑

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)


def collect_fact_urls():
    """8 道 fact 题 × 3 家教师的引用 URL。"""
    qmap = defaultdict(dict)
    for prov in ("aliyun", "tencent", "huawei"):
        p = os.path.join(EXP, f"teacher-v2-{prov}.jsonl")
        if not os.path.exists(p):
            continue
        for line in open(p, encoding="utf-8"):
            r = json.loads(line)
            if r.get("type") != "fact":
                continue
            q = (r.get("question") or "").strip()
            refs = [x.get("url") if isinstance(x, dict) else x for x in (r.get("references") or [])]
            qmap[q][prov] = [u for u in refs if u]
    return qmap


def vendor_of(url):
    for v, d in F.VENDOR_DOMAIN.items():
        if re.sub(r"^https?://([^/]+).*", r"\1", url).endswith(d):
            return v
    return "other"


def main():
    qmap = collect_fact_urls()
    urls = set()
    for v in qmap.values():
        for lst in v.values():
            urls |= set(lst)
    print(f"fact 题 {len(qmap)} 道 | 去重 URL {len(urls)} 个")

    out = os.path.join(HERE, "docs-fact.jsonl")
    fout = open(out, "w", encoding="utf-8")
    stats = defaultdict(lambda: [0, 0])
    last = defaultdict(float)
    done = 0

    for url in sorted(urls):
        vendor = vendor_of(url)
        if vendor == "other":                      # 非三家域名（AWS/百度），跳过
            continue
        if vendor == "huawei":                     # WAF，直接伪文档
            rec = {"url": url, "vendor": vendor, "text": F.pseudo_doc(url, vendor), "kind": "pseudo"}
            stats[vendor][1] += 1
            fout.write(json.dumps(rec, ensure_ascii=False) + "\n"); fout.flush()
            done += 1
            continue
        w = 0.3 - (time.time() - last[vendor])
        if w > 0:
            time.sleep(w)
        try:
            html, _ = F.fetch(url)
            last[vendor] = time.time()
            text = F.extract_text(html, vendor)
            if len(text) < 300:
                raise ValueError(f"{len(text)}字")
            rec = {"url": url, "vendor": vendor, "text": text, "kind": "full"}
            stats[vendor][0] += 1
        except Exception as e:
            last[vendor] = time.time()
            rec = {"url": url, "vendor": vendor, "text": F.pseudo_doc(url, vendor), "kind": "pseudo"}
            stats[vendor][1] += 1
        fout.write(json.dumps(rec, ensure_ascii=False) + "\n"); fout.flush()
        done += 1
        if done % 10 == 0:
            print(f"  {done}/{len(urls)}", flush=True)

    fout.close()
    print(f"\n=== 定向抓取汇总（{out}）===")
    for v, (ok, ps) in stats.items():
        print(f"  {v:<8} 正文 {ok:>3} | 伪文档 {ps:>3}")


if __name__ == "__main__":
    main()
