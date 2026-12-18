#!/usr/bin/env python3
"""标注 B 辅助：为每条在证据页里定位支持/反驳某答案的行。

用法:
  python3 judge_b40.py            # 全部 40 条
  python3 judge_b40.py G-01 G-05  # 指定条目
逻辑: answer 中的数字 + 手工关键词（KEYWORDS），在页面里找命中行，每条最多 6 行。
"""
import csv
import os
import re
import sys

CSV = "/home/yuanwu/cspm/.project/research/vecd/experiments/annotation-batch/annotate-40-B.csv"
PAGES = "pages_g40"

KEYWORDS = {
    "G-01": ["默认安全组", "允许", "入方向"],
    "G-02": ["全局", "区域级", "物理区域"],
    "G-03": ["阻止桶公开访问", "2025", "公开"],
    "G-04": ["免费", "收费", "计费"],
    "G-05": ["SSE-C", "SSE-OBS", "SSE-KMS", "桶级"],
    "G-06": ["8635", "端口"],
    "G-07": ["7 天", "7天", "保留", "转储"],
    "G-08": ["BucketName.Endpoint", "终端节点"],
    "G-09": ["默认安全组", "允许", "入方向"],
    "G-10": ["1024", "65535", "12017", "33071"],
    "G-11": ["长期", "临时", "扮演"],
    "G-12": ["继承", "ACL", "权限"],
    "G-13": ["登录日志", "SQL 洞察", "默认"],
    "G-14": ["服务密钥", "免费", "默认密钥"],
    "G-15": ["出方向", "允许", "默认"],
    "G-16": ["2 个", "AccessKey", "最多"],
    "G-17": ["366", "预删除", "7"],
    "G-18": ["完全托管", "KMS", "无"],
    "G-19": ["365", "轮转"],
    "G-20": ["数据事件", "默认", "跟踪"],
    "G-21": ["默认", "策略", "权限"],
    "G-22": ["私有读写", "默认"],
    "G-23": ["CLS", "日志流", "弹性网卡"],
    "G-24": ["云产品密钥", "CMK", "0.4"],
    "G-25": ["27017", "协议端口"],
    "G-26": ["敏感操作", "平台"],
    "G-27": ["SSE-C", "SSE-KMS", "SSE-COS"],
    "G-28": ["SSE-COS", "SSE-KMS", "桶"],
    "G-29": ["BucketName-APPID", "APPID", "格式"],
    "G-30": ["优先级", "安全组"],
    "G-31": ["default version", "managed polic", "cannot"],
    "G-32": ["20 KB", "20KB", "size"],
    "G-33": ["EnableLogFileValidation", "default", "false"],
    "G-34": ["monthly", "no additional", "AWS managed"],
    "G-35": ["no inbound", "no rules", "inbound rules"],
    "G-36": ["max-aggregation-interval", "600"],
    "G-37": ["region", "Event history"],
    "G-38": ["trust polic", "principal"],
    "G-39": ["27017", "port"],
    "G-40": ["not the same", "root user"],
}


def main() -> int:
    rows = {r["id"]: r for r in csv.DictReader(open(CSV, encoding="utf-8-sig"))}
    ids = sys.argv[1:] or list(rows)
    for gid in ids:
        r = rows[gid]
        path = os.path.join(PAGES, gid + ".txt")
        if not os.path.exists(path):
            print(f"[{gid}] MISSING")
            continue
        lines = open(path, encoding="utf-8").read().split("\n")
        nums = set(re.findall(r"\d+(?:\.\d+)?", r["官方答案（参考）"]))
        kws = KEYWORDS.get(gid, []) + sorted(nums)
        print(f"[{gid}] {r['问题'][:60]}")
        print(f"   A: {r['官方答案（参考）'][:110]}")
        shown = 0
        for i, ln in enumerate(lines):
            s = ln.strip()
            if len(s) < 15 or len(s) > 400:
                continue
            if any(k and k.lower() in s.lower() for k in kws):
                print(f"   L{i}: {s[:230]}")
                shown += 1
                if shown >= 6:
                    break
        if not shown:
            print("   (无命中行)")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
