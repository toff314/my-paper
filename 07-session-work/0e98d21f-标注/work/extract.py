#!/usr/bin/env python3
"""按关键词从已抓正文里定位候选句。

用法: python3 extract.py <pages_dir> <id> "<kw1>" "<kw2>" ...
输出: 命中行（含行号，去重，最多 12 条）
"""
import os
import re
import sys


def main() -> int:
    pages, rid, kws = sys.argv[1], sys.argv[2], sys.argv[3:]
    path = os.path.join(pages, rid + ".txt")
    if not os.path.exists(path):
        print(f"[{rid}] MISSING PAGE")
        return 0
    lines = open(path, encoding="utf-8").read().split("\n")
    print(f"[{rid}]")
    seen = set()
    n = 0
    for i, ln in enumerate(lines):
        if len(ln) < 15:
            continue
        for kw in kws:
            if re.search(kw, ln, re.I):
                key = ln[:80]
                if key in seen:
                    break
                seen.add(key)
                s = ln.strip()
                if len(s) > 320:
                    m = re.search(kw, s, re.I)
                    st = max(0, m.start() - 120)
                    s = ("..." if st else "") + s[st : st + 300] + "..."
                print(f"  L{i}: {s}")
                n += 1
                break
        if n >= 12:
            break
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
