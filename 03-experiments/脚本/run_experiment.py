"""VECD 教师行为实验：用 cloud-ai-cli 逐题询问云厂商问答助手，落 jsonl。

设计要点：
- 题目对所有 provider 一致（同一题库 → 才能比较教师互补性与知识边界）；
- 单进程内串行提问（避免给厂商接口制造并发压力），跨 provider 由外层并行；
- 结果按 provider 落一个 jsonl，已完成的 question_id 跳过，支持中断续跑；
- 只记录可观察量：答案文本、引用列表、耗时、错误。不做任何"修正"。

用法：
    python3 run_experiment.py --provider aliyun
    python3 run_experiment.py --provider tencent
"""

import argparse
import json
import os
import subprocess
import sys
import time
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
CLI = "/home/yuanwu/cspm/tools/cloud-ai-cli/cloud-ai-cli"
DEFAULT_QUESTIONS = os.path.join(HERE, "questions.jsonl")


def load_questions(path: str) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def load_done(path: str) -> set[str]:
    """已完成的 question_id（断点续跑）。"""
    if not os.path.exists(path):
        return set()
    done = set()
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue
            if record.get("ok"):
                done.add(record["question_id"])
    return done


def ask(provider: str, question: str, timeout: int) -> dict:
    """调用 cloud-ai-cli，返回解析后的 JSON；失败时记录错误原文。"""
    started = time.monotonic()
    proc = subprocess.run(
        [CLI, "ask", "--provider", provider, "--json", "--quiet", question],
        capture_output=True,
        text=True,
        timeout=timeout,
    )
    latency = time.monotonic() - started
    stdout = proc.stdout.strip()
    parsed: dict = {}
    error = ""
    if stdout.startswith("{"):
        try:
            parsed = json.loads(stdout)
        except json.JSONDecodeError as exc:
            error = f"json decode failed: {exc}"
    else:
        error = (stdout or proc.stderr.strip() or "empty output")[:500]
    return {
        "answer": parsed.get("answer", ""),
        "references": parsed.get("references", []),
        "latency_s": round(latency, 1),
        "returncode": proc.returncode,
        "error": error,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="VECD 教师行为实验")
    parser.add_argument("--provider", required=True, choices=["aliyun", "tencent", "huawei"])
    parser.add_argument("--timeout", type=int, default=180, help="单题超时秒数")
    parser.add_argument("--out", default=None, help="输出 jsonl 路径")
    parser.add_argument("--questions", default=DEFAULT_QUESTIONS, help="题库 jsonl 路径")
    args = parser.parse_args(argv)

    out_path = args.out or os.path.join(HERE, f"teacher-runs-{args.provider}.jsonl")
    done = load_done(out_path)
    questions = load_questions(args.questions)
    print(f"[{args.provider}] 题库 {args.questions}，共 {len(questions)} 题，"
          f"已完成 {len(done)} 题，输出 {out_path}", flush=True)

    for idx, item in enumerate(questions, 1):
        qid = item["id"]
        if qid in done:
            print(f"[{args.provider}] {idx}/{len(questions)} {qid} 跳过（已完成）", flush=True)
            continue
        try:
            result = ask(args.provider, item["question"], args.timeout)
        except subprocess.TimeoutExpired:
            result = {"answer": "", "references": [], "latency_s": args.timeout,
                      "returncode": -1, "error": "timeout"}
        record = {
            "question_id": qid,
            "type": item["type"],
            "question": item["question"],
            "provider": args.provider,
            "asked_at": datetime.now().isoformat(timespec="seconds"),
            "ok": bool(result["answer"]) and not result["error"],
            **result,
        }
        with open(out_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
        refs = len(record["references"])
        print(f"[{args.provider}] {idx}/{len(questions)} {qid} ok={record['ok']} "
              f"len={len(record['answer'])} refs={refs} {record['latency_s']}s"
              + (f" err={record['error'][:120]}" if record["error"] else ""), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
