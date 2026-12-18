"""4 周人工采集调度器：按日期自动决定今天该问哪些题，结果按日归档。

任务总量：3 家 × 40 题 × 3 轮 = 360 次
分摊：28 天（4 周），每天约 13 次

任务排序刻意做成「轮次优先」：先排完全部第 1 轮（120 次，约 9 天），
再排第 2、3 轮。这样同一道题的三次采样天然相隔 ≥9 天，远超"间隔 1 小时"的要求。

用法：
    python3 run_4week_collection.py --check     # 检查三家凭证（需要 cookie 时提示）
    python3 run_4week_collection.py --plan      # 看 28 天怎么分配
    python3 run_4week_collection.py --run       # 跑今天该跑的（按起始日推算）
    python3 run_4week_collection.py --run --day 3   # 指定第几天
    python3 run_4week_collection.py --stats     # 按日期统计进度

结果：
    runs/<YYYY-MM-DD>.jsonl   每行一条完整记录
"""

import argparse
import csv
import io
import json
import os
import sys
from datetime import date, datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import quota  # noqa: E402
import selflearn as sl  # noqa: E402

SHEET_DIR = os.path.join(HERE, "manual-collection")
RUN_DIR = os.path.join(HERE, "runs")
STATE = os.path.join(HERE, "collection-state.json")

PROVIDERS = [("tencent", "腾讯云"), ("aliyun", "阿里云"), ("huawei", "华为云")]
ROUNDS = 3
DAYS = 28
PER_DAY = 13

# 起始日：第一次运行时写入 state，之后按它推算"今天第几天"
DEFAULT_START = "2026-11-02"


def load_questions() -> list[dict]:
    """从 manual-collection 的 sheet 读题库（三家题目相同，取一份）。"""
    path = os.path.join(SHEET_DIR, "sheet-tencent.csv")
    raw = open(path, "rb").read().decode("utf-8-sig")
    rows = list(csv.DictReader(io.StringIO(raw)))
    return [{"qid": r["qid"], "type": r.get("type", ""), "question": r["question"]} for r in rows]


def build_tasks() -> list[dict]:
    """轮次优先排序：先全部 round1，再 round2，再 round3。"""
    qs = load_questions()
    tasks = []
    for rnd in range(1, ROUNDS + 1):
        # 按「题 × 厂商」交错：每天都能覆盖三家，单家失效不会连续废掉几天
        for q in qs:
            for prov, _ in PROVIDERS:
                tasks.append({"provider": prov, "qid": q["qid"], "round": rnd,
                              "type": q["type"], "question": q["question"]})
    return tasks


def load_state() -> dict:
    if os.path.exists(STATE):
        return json.load(open(STATE, encoding="utf-8"))
    st = {"start_date": DEFAULT_START, "created": datetime.now().isoformat(timespec="seconds")}
    json.dump(st, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return st


def day_index(start: str) -> int:
    """今天相对起始日是第几天（1-based）；未开始返回 0。"""
    s = date.fromisoformat(start)
    return (date.today() - s).days + 1


def run_file(d: str) -> str:
    os.makedirs(RUN_DIR, exist_ok=True)
    return os.path.join(RUN_DIR, f"{d}.jsonl")


def completed() -> set[tuple[str, str, int]]:
    """扫描所有 runs/*.jsonl，收集已完成的任务。"""
    done = set()
    if not os.path.isdir(RUN_DIR):
        return done
    for name in os.listdir(RUN_DIR):
        if not name.endswith(".jsonl"):
            continue
        for line in open(os.path.join(RUN_DIR, name), encoding="utf-8"):
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            if r.get("asked"):
                done.add((r["provider"], r["qid"], r["round"]))
    return done


def check_auth() -> bool:
    """检查三家凭证；失败时明确提示需要更新 cookie。"""
    import subprocess
    ok = True
    print("=== 凭证检查 ===")
    for prov, label in PROVIDERS:
        try:
            p = subprocess.run(["/home/yuanwu/cspm/tools/cloud-ai-cli/cloud-ai-cli",
                                "whoami", "--provider", prov],
                               capture_output=True, text=True, timeout=60)
            out = (p.stdout + p.stderr).strip()
            good = p.returncode == 0 and "失效" not in out and "未登录" not in out
            print(f"  {label:<6} {'✅' if good else '❌'} {out[:80]}")
            if not good:
                ok = False
                print(f"         → 需要更新 cookie：")
                print(f"           cd /home/yuanwu/cspm/tools/cloud-ai-cli")
                print(f"           ./cloud-ai-cli auth --provider {prov} --add '<浏览器复制的 cookie>'")
        except Exception as e:  # noqa: BLE001
            ok = False
            print(f"  {label:<6} ❌ 检查失败: {e}")
    return ok


def show_plan() -> None:
    tasks = build_tasks()
    st = load_state()
    print(f"=== 4 周分配（起始 {st['start_date']}，共 {len(tasks)} 次）===\n")
    for d in range(1, DAYS + 1):
        chunk = tasks[(d - 1) * PER_DAY: d * PER_DAY]
        if not chunk:
            break
        start = date.fromisoformat(st["start_date"]) + timedelta(days=d - 1)
        by_p = {}
        for t in chunk:
            by_p[t["provider"]] = by_p.get(t["provider"], 0) + 1
        rnd = {t["round"] for t in chunk}
        print(f"  第 {d:>2} 天（{start}）{len(chunk):>2} 次  轮次{sorted(rnd)}  {by_p}")
    print(f"\n每天约 {PER_DAY} 次；华为云日配额 50，不构成瓶颈。")


def stats() -> None:
    files = sorted(os.listdir(RUN_DIR)) if os.path.isdir(RUN_DIR) else []
    if not files:
        print("还没有任何采集记录。")
        return
    print(f"{'日期':<12}{'次数':>5}{'有答案':>7}{'空':>5}  各厂商")
    total = 0
    for name in files:
        if not name.endswith(".jsonl"):
            continue
        recs = [json.loads(l) for l in open(os.path.join(RUN_DIR, name), encoding="utf-8") if l.strip()]
        ok = sum(1 for r in recs if (r.get("answer") or "").strip())
        by_p = {}
        for r in recs:
            by_p[r["provider"]] = by_p.get(r["provider"], 0) + 1
        total += len(recs)
        print(f"{name[:-6]:<12}{len(recs):>5}{ok:>7}{len(recs)-ok:>5}  {by_p}")
    print(f"\n累计 {total} / 360 次（{(total/360)*100:.0f}%）")


def run_today(day: int | None = None, limit: int | None = None) -> int:
    st = load_state()
    d = day or day_index(st["start_date"])
    if d <= 0:
        print(f"尚未开始（起始日 {st['start_date']}）。到那天再跑，或用 --day 指定。")
        return 0
    tasks = build_tasks()
    chunk = tasks[(d - 1) * PER_DAY: d * PER_DAY]
    done = completed()
    todo = [t for t in chunk if (t["provider"], t["qid"], t["round"]) not in done]
    if limit:
        todo = todo[:limit]
    if not todo:
        print(f"第 {d} 天的 {len(chunk)} 个任务都已完成。")
        return 0

    print(f"=== 第 {d} 天（{date.today()}）待做 {len(todo)} 次 ===\n")
    out_path = run_file(date.today().isoformat())
    ok_n = 0
    for i, t in enumerate(todo, 1):
        # 华为云先查配额
        if t["provider"] == "huawei" and quota.remain("huawei") <= 0:
            print(f"[{i}/{len(todo)}] 华为云今日配额已用尽，剩余任务跳过（明天继续）")
            continue
        r = sl.ask(t["provider"], t["question"], timeout=180)
        if t["provider"] == "huawei":
            quota.record("huawei", note=f"collect:d{d}:{t['qid']}r{t['round']}")
        rec = {**t, "asked": True, "asked_at": datetime.now().isoformat(timespec="seconds"),
               "day": d, "answer": r["answer"], "references": r["references"],
               "latency_s": r["latency_s"], "ok": r["ok"], "error": r.get("error", "")}
        with open(out_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        ok_n += 1 if r["ok"] else 0
        print(f"[{i}/{len(todo)}] {t['provider']:<8}{t['qid']:<4}r{t['round']} "
              f"ok={r['ok']} len={len(r['answer'])} {r['latency_s']}s")
    print(f"\n完成 {len(todo)} 次（有答案 {ok_n}）→ {out_path}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="检查三家凭证")
    ap.add_argument("--plan", action="store_true", help="看 28 天分配")
    ap.add_argument("--run", action="store_true", help="跑今天的任务")
    ap.add_argument("--stats", action="store_true", help="按日期统计")
    ap.add_argument("--day", type=int, default=None, help="指定第几天（覆盖自动推算）")
    ap.add_argument("--limit", type=int, default=None, help="本次最多跑几条")
    args = ap.parse_args(argv)

    if args.check:
        return 0 if check_auth() else 1
    if args.plan:
        show_plan(); return 0
    if args.stats:
        stats(); return 0
    if args.run:
        if not check_auth():
            print("\n⚠️ 有厂商凭证失效，请先更新 cookie 再跑。")
            return 1
        run_today(args.day, args.limit); return 0
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
