# -*- coding: utf-8 -*-
"""交付前自检：按《出题需求-120条.md》第 7 节逐项核对最终 CSV。"""
import collections
import csv
import re

CSV = "/home/yuanwu/cspm/.project/research/vecd/experiments/independent/出题结果-120条.csv"
IMG = "object image"
OK_HOSTS = ("help.aliyun.com", "cloud.tencent.com", "support.huaweicloud.com", "docs.aws.amazon.com")

rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig")))
print("行数:", len(rows))

cnt = collections.Counter(r["类型"] for r in rows)
print("类型配额:", dict(cnt), "→", "OK" if cnt == collections.Counter({"A": 20, "B-1": 20, "B-2": 20, "C": 20, "D": 40}) else "FAIL")

pairs = collections.Counter(r["pair_id"] for r in rows if r["pair_id"].strip())
print("配对数:", len(pairs), "重复/错配:", {k: v for k, v in pairs.items() if v != 2})

print("领域:", dict(collections.Counter(r["领域"] for r in rows)))
single = collections.Counter(r["厂商"] for r in rows if " vs " not in r["厂商"])
print("厂商（单家）:", dict(single))
print("对比题:", sum(1 for r in rows if " vs " in r["厂商"]))
print("厂商覆盖:", sorted(single))

bad_paren = [(r["id"], r["问题"]) for r in rows if re.search(r"[（(][^）)]*[）)]", r["问题"])]
bad_len = [(r["id"], len(r["问题"])) for r in rows if not 12 <= len(r["问题"]) <= 120]
print("括号注解:", bad_paren)
print("长度越界:", bad_len)

no_ev = [r["id"] for r in rows if r["类型"] in ("A", "D") and (not r["证据URL"].strip() or r["证据URL"].strip() == "—")]
bad_ev = [r["id"] for r in rows if r["证据URL"].strip() not in ("—", "") and not r["证据URL"].startswith("https://")]
bad_host = [(r["id"], r["证据URL"]) for r in rows if r["证据URL"].startswith("https://")
            and not any(h in r["证据URL"] for h in OK_HOSTS)]
un_ok = [r["id"] for r in rows if r["类型"] in ("B-1", "B-2", "C") and not r["答案"].startswith("不可答")]
print("可答缺证据:", no_ev, " 非官方域:", bad_host, " 不可答未以「不可答」开头:", un_ok)

my = re.compile(r"我的|我们的|我负责|我司|我们公司")
wrong_my = [r["id"] for r in rows
            if (r["类型"] in ("A", "C") and not my.search(r["问题"]))
            or (r["类型"] in ("B-1", "B-2") and my.search(r["问题"]))]
print("「我的」用法不符:", wrong_my)

dup = [q for q, c in collections.Counter(r["问题"] for r in rows).items() if c > 1]
print("重复题面:", dup)
