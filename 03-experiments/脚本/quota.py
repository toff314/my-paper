"""华为云每日配额账本：记录调用、统计当日用量、到上限自动停。

为什么需要：华为云助手有每日提问上限，超限后**所有请求统一返回**「次数已超上限」，
与"域外静默拒答"在程序侧完全同形（都是 0 字返回）。一旦在采集途中超限，
后半段数据全部作废，且无法事后区分。所以必须在调用前就卡住。

配额估计（观测值，非官方数字）：
    2026-10-29 新账号：gold 评测 40 次 + 重跑 21 次 ≈ 61 次后触发超限
    保守按 **50 次/天** 安排，留 10 次余量

用法：
    python3 quota.py                 # 看今日用量
    python3 quota.py --plan          # 看未来三天的分配
    python3 quota.py --record huawei --n 1   # 手工记一次（采集脚本会自动记）
"""

import argparse
import json
import os
import sys
from datetime import date, datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "quota-log.jsonl")

# 每日配额（保守值；观测上限约 60，留余量）
DAILY_CAP = {"huawei": 50, "aliyun": 999, "tencent": 999}


def today() -> str:
    return date.today().isoformat()


def load_log() -> list[dict]:
    if not os.path.exists(LOG):
        return []
    out = []
    for line in open(LOG, encoding="utf-8"):
        line = line.strip()
        if line:
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return out


def used(provider: str, day: str | None = None) -> int:
    day = day or today()
    return sum(1 for r in load_log()
               if r.get("provider") == provider and (r.get("at", "")[:10] == day))


def remain(provider: str) -> int:
    return max(0, DAILY_CAP.get(provider, 999) - used(provider))


def record(provider: str, n: int = 1, note: str = "") -> None:
    with open(LOG, "a", encoding="utf-8") as f:
        for _ in range(n):
            f.write(json.dumps({"provider": provider, "n": 1,
                                "at": datetime.now().isoformat(timespec="seconds"),
                                "note": note}, ensure_ascii=False) + "\n")


def guard(provider: str, need: int = 1) -> bool:
    """调采集前先问一句：今天还够不够。不够就别开始。"""
    r = remain(provider)
    if r < need:
        print(f"⚠️ {provider} 今日剩余配额 {r} < 需要 {need}，已停止。"
              f"（上限 {DAILY_CAP.get(provider)}，已用 {used(provider)}）", file=sys.stderr)
        return False
    return True


def backfill_from_results() -> None:
    """把已有结果文件里的调用回填进账本（只回填华为云）。"""
    if load_log():
        print("账本已有记录，跳过回填")
        return
    sources = ["teacher-v2-huawei.jsonl", "gold-eval-huawei.jsonl", "rerun-huawei.jsonl"]
    n = 0
    for name in sources:
        path = os.path.join(HERE, name)
        if not os.path.exists(path):
            continue
        for line in open(path, encoding="utf-8"):
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            at = r.get("asked_at") or r.get("fetched_at") or ""
            if not at:
                continue
            with open(LOG, "a", encoding="utf-8") as f:
                f.write(json.dumps({"provider": "huawei", "n": 1, "at": at,
                                    "note": f"backfill:{name}"}, ensure_ascii=False) + "\n")
            n += 1
    print(f"回填 {n} 条华为云调用记录")


def show_plan() -> None:
    print("=== 华为云每日配额分配（按 50 次/天）===\n")
    plan = [
        ("第 1 天", "验证空答案（21 条） + gold 自家 10 条【交替跑】", 31,
         "决定 §4.4 是否成立，最高优先"),
        ("第 2 天", "gold 他云 30 条 + 追问 15 条", 45,
         "gold 必须换成自家/他云交替顺序"),
        ("第 3 天", "追问剩余 25 条", 25,
         "补齐三家追问对比"),
        ("第 4 天", "重复采样 38 次（每题 2 次）", 38,
         "自一致性，可最后做"),
    ]
    for d, task, n, why in plan:
        print(f"{d}：{n:>2} 次 ｜ {task}")
        print(f"        └ {why}")
    print(f"\n合计 {(31+45+25+38)} 次，按 50/天 需 4 天。每天跑完自动记账，超限前刹车。")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--record", help="记一次调用（provider）")
    ap.add_argument("--n", type=int, default=1)
    ap.add_argument("--note", default="")
    ap.add_argument("--plan", action="store_true", help="显示每日分配")
    ap.add_argument("--backfill", action="store_true", help="从已有结果回填账本")
    args = ap.parse_args(argv)

    if args.backfill:
        backfill_from_results()
        return 0
    if args.record:
        record(args.record, args.n, args.note)
        print(f"已记 {args.record} × {args.n}")
        return 0
    if args.plan:
        show_plan()
        return 0

    print(f"日期：{today()}")
    for p in ("huawei", "aliyun", "tencent"):
        cap = DAILY_CAP.get(p)
        u = used(p)
        cap_s = f"{cap}" if cap < 999 else "无限制"
        print(f"  {p:<8} 已用 {u:>3} / {cap_s:<8} 剩余 {remain(p)}")
    if used("huawei") >= DAILY_CAP["huawei"]:
        print("\n⚠️ 华为云今日配额已用尽，明天再跑。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
