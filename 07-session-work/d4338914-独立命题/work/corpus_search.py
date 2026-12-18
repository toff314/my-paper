# -*- coding: utf-8 -*-
"""在 vecd 语料里按关键词检索官方文档 URL 与原文片段。"""
import json
import sys
import glob
import os

ROOT = "/home/yuanwu/cspm/.project/research/vecd"
FILES = []
for p in glob.glob(ROOT + "/**/*.jsonl", recursive=True):
    FILES.append(p)


def records():
    for f in FILES:
        try:
            with open(f, encoding="utf-8") as fh:
                for line in fh:
                    line = line.strip()
                    if not line.startswith("{"):
                        continue
                    try:
                        r = json.loads(line)
                    except Exception:
                        continue
                    if isinstance(r, dict) and r.get("evidence_url"):
                        r["_file"] = os.path.basename(f)
                        yield r
        except Exception:
            continue


def main():
    kws = sys.argv[1:]
    seen = set()
    for r in records():
        blob = json.dumps(r, ensure_ascii=False)
        if all(k in blob for k in kws):
            key = (r.get("evidence_url"), r.get("question"))
            if key in seen:
                continue
            seen.add(key)
            print(f"URL: {r.get('evidence_url')}")
            print(f"Q  : {r.get('question')}")
            print(f"QUOTE: {(r.get('evidence_quote') or '')[:160]}")
            print(f"FILE: {r['_file']}\n")


if __name__ == "__main__":
    main()
