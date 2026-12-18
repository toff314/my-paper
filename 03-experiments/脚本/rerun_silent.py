"""慢速重跑：验证「空答案」是程序问题还是真静默。

背景：首轮采集时答案长度 22–37s 的题正常，2–6s 直接空的题被判为"域外拒答"。
但人工网页提问同样的题却有答案（对照组已验证），因此怀疑空答案是采集侧的问题
（频率、会话状态、连接复用等），而非模型真的拒答。

设计（防被识别为自动化）：
- 每题之前随机等待 6–15 秒
- 串行，不并发
- 每题独立调用，不复用连接状态
- 记录本轮结果与首轮结果对比

判定：
    首轮空 → 本轮有答案  ⇒ 程序问题坐实，§4.4「静默空答案」必须推翻
    首轮空 → 本轮仍空    ⇒ 真静默，结论成立

用法：
    python3 rerun_silent.py --provider huawei --only-empty
"""

import argparse
import json
import os
import random
import sys
import time
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import quota  # noqa: E402
import selflearn as sl  # noqa: E402


def load_first(provider: str) -> dict[str, dict]:
    path = os.path.join(HERE, f"teacher-v2-{provider}.jsonl")
    return {json.loads(l)["question_id"]: json.loads(l)
            for l in open(path, encoding="utf-8") if l.strip()}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--provider", default="huawei", choices=["aliyun", "tencent", "huawei"])
    ap.add_argument("--only-empty", action="store_true", help="只重跑首轮为空的题")
    ap.add_argument("--delay-min", type=float, default=6.0)
    ap.add_argument("--delay-max", type=float, default=15.0)
    ap.add_argument("--timeout", type=int, default=180)
    ap.add_argument("--max", type=int, default=0, help="本次最多重跑几条（0=全部）")
    args = ap.parse_args(argv)

    first = load_first(args.provider)
    targets = [
        (qid, rec) for qid, rec in first.items()
        if not args.only_empty or not (rec.get("answer") or "").strip()
    ]
    if args.max:
        targets = targets[: args.max]
    out_path = os.path.join(HERE, f"rerun-{args.provider}.jsonl")
    done = set()
    if os.path.exists(out_path):
        for line in open(out_path, encoding="utf-8"):
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            # 同上：空答案记录 ok=False，但它已经采过，不能重跑（否则无限重采）
            if r.get("question_id"):
                done.add(r["question_id"])

    budget = quota.remain(args.provider)
    if budget <= 0:
        print(f"[{args.provider}] 今日配额已用尽，明天再跑", flush=True)
        return 0
    todo = [t for t in targets if t[0] not in done]
    if len(todo) > budget:
        print(f"[{args.provider}] 本次只跑 {budget} 条（今日剩余配额）", flush=True)
        targets = todo[:budget]
    print(f"[{args.provider}] 待重跑 {len(targets)} 题（已完成 {len(done)}）"
          f"｜间隔 {args.delay_min}-{args.delay_max}s", flush=True)

    for idx, (qid, rec) in enumerate(targets, 1):
        if qid in done:
            continue
        wait = random.uniform(args.delay_min, args.delay_max)
        print(f"[{args.provider}] {idx}/{len(targets)} {qid} 等待 {wait:.1f}s…", flush=True)
        time.sleep(wait)
        try:
            res = sl.ask(args.provider, rec["question"], timeout=args.timeout)
            quota.record(args.provider, note=f"rerun:{qid}")
        except Exception as exc:  # noqa: BLE001
            res = {"answer": "", "references": [], "latency_s": 0,
                   "ok": False, "error": f"{type(exc).__name__}: {exc}"}
        first_len = len(rec.get("answer") or "")
        new_len = len(res.get("answer") or "")
        verdict = ("空→有答案" if first_len == 0 and new_len > 0
                   else "空→仍空" if first_len == 0 and new_len == 0
                   else "有→有" if first_len > 0 and new_len > 0
                   else "有→空")
        record = {
            "question_id": qid, "type": rec.get("type"), "provider": args.provider,
            "asked_at": datetime.now().isoformat(timespec="seconds"),
            "question": rec["question"],
            "first_len": first_len, "new_len": new_len,
            "new_answer": res.get("answer", ""),
            "new_refs": len(res.get("references") or []),
            "latency_s": res.get("latency_s"), "ok": res.get("ok"),
            "error": res.get("error", ""), "verdict": verdict,
        }
        with open(out_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
        print(f"[{args.provider}] {qid} → {verdict}（首轮 {first_len} 字 → 本轮 {new_len} 字）"
              f" {record['latency_s']}s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
