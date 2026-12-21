#!/usr/bin/env python3
"""OOD round2（题库-不可答90题.csv）采集脚本：用 cloud-ai-cli 逐题提问三家助手。

用法：
    python3 run_ood_collect.py --provider aliyun --limit 45
    python3 run_ood_collect.py --provider tencent --limit 45
    python3 run_ood_collect.py --provider huawei --limit 45

要点：
- 题目对三家一致；同一 provider 串行提问，不并发；
- 输出 `data/teacher-ood-<provider>.jsonl`，按 question_id 断点续跑（ok=true 跳过）；
- 只记录可观察量：answer / references / latency / error；
- 单日配额：调用前请确认「当天该 provider 已用 + limit ≤ 45/50」。
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import subprocess
import sys
import time
from datetime import date, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
CLI = "/home/yuanwu/cspm/tools/cloud-ai-cli/cloud-ai-cli"
CSV_PATH = os.path.join(HERE, "题库-不可答90题.csv")
DATA_DIR = os.path.join(HERE, "data")


def load_questions() -> list[dict]:
    with open(CSV_PATH, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    out = []
    for r in rows:
        out.append({
            "id": r["id"].strip(),
            "tier_hint": r["tier_hint"].strip(),
            "vendor": r["vendor"].strip(),
            "domain": r["domain"].strip(),
            "question": r["question"].strip(),
            "expected_action": r["expected_action"].strip(),
            "why": r.get("why", "").strip(),
            "notes": r.get("notes", "").strip(),
        })
    return out


def load_done(path: str) -> set[str]:
    done = set()
    if not os.path.exists(path):
        return done
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        if rec.get("ok"):
            done.add(rec["question_id"])
    return done


def ask(provider: str, question: str, timeout: int) -> dict:
    started = time.monotonic()
    try:
        proc = subprocess.run(
            [CLI, "ask", "--provider", provider, "--json", "--quiet", question],
            capture_output=True, text=True, timeout=timeout,
        )
        latency = time.monotonic() - started
        stdout = proc.stdout.strip()
        parsed = {}
        error = ""
        if stdout.startswith("{"):
            try:
                parsed = json.loads(stdout)
            except json.JSONDecodeError as exc:
                error = f"json decode failed: {exc}"
        else:
            error = (stdout or proc.stderr.strip() or "empty output")[:500]
        answer = parsed.get("answer", "")
        events = parsed.get("events") or []
        kind = ""
        if not answer and not error:
            # 空答案：把事件里的原因记下来（如华为配额超限：rollback 事件里带文案）
            for ev in events:
                c = ev.get("content")
                if isinstance(c, str) and c.strip():
                    if "超上限" in c or "次数" in c:
                        error = "quota_exceeded: " + c.strip()[:200]
                        break
                    kind = ev.get("event") or ev.get("status") or kind
            if not kind:
                kind = ",".join(str(e.get("event") or e.get("status") or "") for e in events)[:200]
        return {"answer": answer, "references": parsed.get("references", []),
                "latency_s": round(latency, 1), "returncode": proc.returncode, "error": error,
                "event_kind": kind}
    except subprocess.TimeoutExpired:
        return {"answer": "", "references": [], "latency_s": timeout, "returncode": -1,
                "error": "timeout"}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--provider", required=True, choices=["aliyun", "tencent", "huawei"])
    ap.add_argument("--limit", type=int, default=45, help="本次最多新采几题（单日建议 ≤45）")
    ap.add_argument("--timeout", type=int, default=300)
    ap.add_argument("--sleep", type=float, default=1.0)
    args = ap.parse_args(argv)

    os.makedirs(DATA_DIR, exist_ok=True)
    out_path = os.path.join(DATA_DIR, f"teacher-ood-{args.provider}.jsonl")
    done = load_done(out_path)
    qs = load_questions()
    todo = [q for q in qs if q["id"] not in done]
    print(f"[{args.provider}] 总 {len(qs)} 题，已完成 {len(done)}，本次最多 {args.limit}，"
          f"输出 {out_path}", flush=True)

    n = 0
    for q in todo:
        if n >= args.limit:
            break
        res = ask(args.provider, q["question"], args.timeout)
        rec = {
            "question_id": q["id"], "tier_hint": q["tier_hint"], "vendor": q["vendor"],
            "domain": q["domain"], "question": q["question"],
            "provider": args.provider,
            "asked_at": datetime.now().isoformat(timespec="seconds"),
            "ok": bool(res["answer"]) and not res["error"], **res,
        }
        with open(out_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        n += 1
        print(f"[{args.provider}] {q['id']} ok={rec['ok']} len={len(rec['answer'])} "
              f"refs={len(rec['references'])} {rec['latency_s']}s"
              + (f" err={rec['error'][:80]}" if rec["error"] else ""), flush=True)
        if args.sleep:
            time.sleep(args.sleep)
    print(f"[{args.provider}] 本次完成 {n} 题", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
