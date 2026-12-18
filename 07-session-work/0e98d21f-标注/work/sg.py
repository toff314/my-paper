#!/usr/bin/env python3
"""sogou 搜索，提取 support.huaweicloud.com 官方文档链接。

用法: python3 sg.py "query1" "query2" ...
"""
import re
import sys

import requests

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
)


def main() -> int:
    for q in sys.argv[1:]:
        print("### " + q)
        try:
            r = requests.get(
                "https://www.sogou.com/web",
                params={"query": q},
                headers={"User-Agent": UA, "Accept-Language": "zh-CN,zh;q=0.9"},
                timeout=25,
            )
            s = r.text
        except Exception as e:  # noqa: BLE001
            print("FAIL", e)
            continue
        urls = re.findall(r"https?://support\.huaweicloud\.com/[A-Za-z0-9_\-./?=&%]+", s)
        seen = []
        for u in urls:
            if u not in seen:
                seen.append(u)
        for u in seen[:15]:
            print("-", u)
        if not seen:
            print("(no result)")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
