#!/usr/bin/env python3
"""标注 B 辅助 v2：自动检测答案是否被证据页支撑。

对每条 answer 生成中文 6-gram（或英文 4-gram）片段，在去空白的页面正文里查找，
输出命中率与命中上下文。命中率低 = 该条需要人工细看（可能答错或页面未抓全）。
"""
import csv
import glob
import os
import re
import sys

CSV = "/home/yuanwu/cspm/.project/research/vecd/experiments/annotation-batch/annotate-60-B.csv"
PAGES = "pages_h60"


def norm(s: str) -> str:
    return re.sub(r"\s+", "", s)


def grams(ans: str, n: int = 6) -> list[str]:
    ans = norm(ans)
    segs = re.findall(r"[\u4e00-\u9fa5]{6,}", ans)
    out = []
    for seg in segs:
        for i in range(0, len(seg) - n + 1):
            out.append(seg[i : i + n])
    if not out:
        words = re.findall(r"[A-Za-z]{4,}", ans)
        for i in range(0, max(1, len(words) - 3)):
            out.append(" ".join(words[i : i + 3]))
    return out


def main() -> int:
    rows = {r["id"]: r for r in csv.DictReader(open(CSV, encoding="utf-8-sig"))}
    ids = sys.argv[1:] or list(rows)
    for gid in ids:
        r = rows[gid]
        path = os.path.join(PAGES, gid + ".txt")
        page = norm(open(path, encoding="utf-8").read()) if os.path.exists(path) else ""
        gs = grams(r["官方答案（参考）"])
        hit = [g for g in gs if g in page]
        ratio = len(hit) / len(gs) if gs else 0
        nums = re.findall(r"\d+(?:\.\d+)?", r["官方答案（参考）"])
        num_ok = [n for n in nums if n in page]
        print(f"[{gid}] 支撑率 {ratio:.0%}（{len(hit)}/{len(gs)}） 数字 {num_ok}/{nums or '-'}")
        print(f"   A: {r['官方答案（参考）'][:100]}")
        if hit:
            print(f"   hit: {hit[0]} … {hit[-1]}")
        if ratio < 0.4 or (nums and len(num_ok) < len(nums)):
            print("   >>> 需人工细看")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
