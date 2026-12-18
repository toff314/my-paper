#!/usr/bin/env python3
"""阶段 1：抓取文档池正文。

来源：三家教师实际引用过的 URL（已去重 1150 篇）。
约束：
- 单域限速 >= 1s，遵守 robots.txt
- 腾讯云需 gzip 解压；阿里云为 SPA，尝试定向抽取；华为云被 WAF 拦截 → 构造伪文档
- 只抓正文用于检索，不重发、不训练

用法：
    python3 fetch_docs.py --limit 40 --out docs.jsonl
"""

import argparse
import gzip
import io
import json
import os
import re
import sys
import time
import urllib.request
import urllib.robotparser
from html.parser import HTMLParser
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"

VENDOR_DOMAIN = {
    "aliyun": "help.aliyun.com",
    "tencent": "cloud.tencent.com",
    "huawei": "support.huaweicloud.com",
}


def collect_urls():
    """从三家教师的回答记录里收集被引用的 URL。"""
    by_vendor = defaultdict(set)
    for prov in ("aliyun", "tencent", "huawei"):
        path = os.path.join(EXP, f"teacher-v2-{prov}.jsonl")
        if not os.path.exists(path):
            continue
        for line in open(path, encoding="utf-8"):
            r = json.loads(line)
            for x in r.get("references") or []:
                u = x.get("url") if isinstance(x, dict) else x
                if not u:
                    continue
                dom = re.sub(r"^https?://([^/]+).*", r"\1", u)
                for v, d in VENDOR_DOMAIN.items():
                    if dom.endswith(d):
                        by_vendor[v].add(u.split("#")[0].rstrip("/"))
    return by_vendor


_ROBOTS = {}


def robots_ok(url, timeout=6):
    """每个域只取一次 robots.txt，并缓存；失败时不阻塞（保守放行但限速）。"""
    m = re.match(r"(https?://[^/]+)", url)
    if not m:
        return True
    base = m.group(1)
    if base not in _ROBOTS:
        rp = urllib.robotparser.RobotFileParser()
        try:
            req = urllib.request.Request(base + "/robots.txt", headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                rp.parse(r.read().decode("utf-8", "ignore").splitlines())
        except Exception:
            rp = None
        _ROBOTS[base] = rp
    rp = _ROBOTS[base]
    if rp is None:
        return True
    try:
        return rp.can_fetch(UA, url)
    except Exception:
        return True


def fetch(url, timeout=10):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read()
        if r.headers.get("Content-Encoding") == "gzip":
            raw = gzip.decompress(raw)
        return raw.decode("utf-8", "ignore"), r.status


CONTENT_ID = {
    "tencent": "docArticleContent",      # Slate 富文本容器
    "aliyun": "pc-markdown-container",   # markdown 渲染容器
}


class _ById(HTMLParser):
    """按 id 抓取子树纯文本。"""

    def __init__(self, target):
        super().__init__()
        self.target = target
        self.depth = 0
        self.on = False
        self.buf = []

    def handle_starttag(self, tag, attrs):
        if not self.on:
            if dict(attrs).get("id") == self.target:
                self.on = True
                self.depth = 1
            return
        if tag not in ("br", "img", "meta", "input", "hr", "link"):
            self.depth += 1

    def handle_endtag(self, tag):
        if self.on:
            self.depth -= 1
            if self.depth == 0:
                self.on = False

    def handle_data(self, data):
        if self.on and data.strip():
            self.buf.append(data.strip())


def extract_text(html, vendor):
    """优先按已知容器 id 精确提取；失败则退化为全文去标签。"""
    tid = CONTENT_ID.get(vendor)
    if tid:
        p = _ById(tid)
        try:
            p.feed(html)
        except Exception:
            pass
        text = " ".join(p.buf)
        if len(text) >= 300:
            return text
    # 退化：去脚本样式后全文取中文段落
    h = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", h)
    t = re.sub(r"&nbsp;|&#\d+;", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t


def pseudo_doc(url, vendor):
    """抓不到正文时，用 URL 路径 + 域名构造可检索的伪文档。"""
    path = re.sub(r"^https?://[^/]+/?", "", url)
    segs = [s for s in re.split(r"[/_\-.]", path) if len(s) > 2]
    return " ".join(segs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=40)
    ap.add_argument("--out", default=os.path.join(HERE, "docs.jsonl"))
    ap.add_argument("--delay", type=float, default=1.0)
    a = ap.parse_args()

    by_vendor = collect_urls()
    for v, s in by_vendor.items():
        print(f"{v}: {len(s)} 篇被引用")

    records = []
    fout = open(a.out, "w", encoding="utf-8")   # 增量写，中断也保留已有
    stats = defaultdict(lambda: {"ok": 0, "fail": 0, "chars": 0})
    last_hit = defaultdict(float)

    # 每个厂商取前 N，保证池子构成可控
    quota = max(1, a.limit // len(by_vendor))
    for vendor, urls in by_vendor.items():
        for url in sorted(urls)[:quota]:
            if vendor == "huawei":
                # WAF 拦截（EdgeOne），实测无法绕过；直接构造伪文档避免每篇 10s 超时
                stats[vendor]["fail"] += 1
                rec = {"url": url, "vendor": vendor, "text": pseudo_doc(url, vendor), "kind": "pseudo"}
                records.append(rec); fout.write(json.dumps(rec, ensure_ascii=False) + "\n"); fout.flush()
                continue
            if not robots_ok(url):
                stats[vendor]["fail"] += 1
                continue
            wait = a.delay - (time.time() - last_hit[vendor])
            if wait > 0:
                time.sleep(wait)
            try:
                html, code = fetch(url)
                last_hit[vendor] = time.time()
                text = extract_text(html, vendor)
                if len(text) < 300:          # 正文过短 → 判为抓取失败
                    raise ValueError(f"正文仅 {len(text)} 字（疑似 WAF/SPA）")
                stats[vendor]["ok"] += 1
                stats[vendor]["chars"] += len(text)
                rec = {"url": url, "vendor": vendor, "text": text, "kind": "full"}
                records.append(rec); fout.write(json.dumps(rec, ensure_ascii=False) + "\n"); fout.flush()
                print(f"  ✓ {vendor} {len(text):>6}字 {url[:70]}", flush=True)
            except Exception as e:
                last_hit[vendor] = time.time()
                stats[vendor]["fail"] += 1
                rec = {"url": url, "vendor": vendor, "text": pseudo_doc(url, vendor), "kind": "pseudo"}
                records.append(rec); fout.write(json.dumps(rec, ensure_ascii=False) + "\n"); fout.flush()
                print(f"  ✗ {vendor} {type(e).__name__}: {str(e)[:40]} {url[:60]}", flush=True)

    fout.close()

    print(f"\n=== 抓取汇总 ===")
    for v, s in stats.items():
        tot = s["ok"] + s["fail"]
        rate = s["ok"] / tot * 100 if tot else 0
        avg = s["chars"] // s["ok"] if s["ok"] else 0
        print(f"  {v:<8} 成功 {s['ok']:>3}/{tot:<3} ({rate:>3.0f}%)  平均 {avg:>5} 字")
    print(f"\n输出 {a.out}：{len(records)} 条（full={sum(1 for r in records if r['kind']=='full')}, "
          f"pseudo={sum(1 for r in records if r['kind']=='pseudo')}）")


if __name__ == "__main__":
    main()
