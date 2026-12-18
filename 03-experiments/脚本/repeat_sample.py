"""重复采样：对已有答案的题再问 N 次，用于估计教师自一致性。

目的（对应报告 §8.2"单次采样"的限制）：
    同一问题、同一教师、同一会话条件，重复提问是否稳定？
    不稳定的题不能用作评测样本——否则测到的是噪声而不是能力。

为什么只对"首轮有答案"的题重复：
    空答案题已经证明是域外拒答（模式 B），重复它只会重复拒答，信息量为零。

输出：teacher-v2-repeat-<provider>.jsonl
    {question_id, provider, run(2..N), answer, references, latency_s, ok,
     sim_to_run1}   # sim_to_run1 = 与首轮答案的字符级相似度（快速代理）

用法：
    python3 repeat_sample.py --provider tencent --repeat 2
"""

import argparse
import difflib
import json
import os
import sys
import time
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import selflearn as sl  # noqa: E402


def load_first_round(provider: str) -> list[dict]:
    path = os.path.join(HERE, f"teacher-v2-{provider}.jsonl")
    if not os.path.exists(path):
        raise SystemExit(f"缺少首轮数据：{path}")
    rows = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
    return [r for r in rows if r.get("ok") and (r.get("answer") or "").strip()]


def similarity(a: str, b: str) -> float:
    """字符级相似度（difflib），仅作稳定性代理，不做语义判断。"""
    if not a or not b:
        return 0.0
    return round(difflib.SequenceMatcher(None, a[:4000], b[:4000]).ratio(), 4)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="重复采样测自一致性")
    ap.add_argument("--provider", required=True, choices=["aliyun", "tencent", "huawei"])
    ap.add_argument("--repeat", type=int, default=2, help="额外跑几次（不含首轮）")
    ap.add_argument("--timeout", type=int, default=180)
    ap.add_argument("--limit", type=int, default=0, help="最多重复多少题（0=全部）")
    args = ap.parse_args(argv)

    out_path = os.path.join(HERE, f"teacher-v2-repeat-{args.provider}.jsonl")
    done: set[tuple[str, int]] = set()
    if os.path.exists(out_path):
        for line in open(out_path, encoding="utf-8"):
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            if r.get("ok"):
                done.add((r["question_id"], r["run"]))

    first = load_first_round(args.provider)
    if args.limit:
        first = first[: args.limit]
    total = len(first) * args.repeat
    print(f"[{args.provider}] 首轮有效 {len(first)} 题 × 重复 {args.repeat} = {total} 次调用",
          flush=True)

    n = 0
    for rec in first:
        qid = rec["question_id"]
        for run in range(2, 2 + args.repeat):
            if (qid, run) in done:
                continue
            n += 1
            try:
                res = sl.ask(args.provider, rec["question"], timeout=args.timeout)
            except Exception as exc:  # noqa: BLE001
                res = {"answer": "", "references": [], "latency_s": 0,
                       "ok": False, "error": f"{type(exc).__name__}: {exc}"}
            record = {
                "question_id": qid,
                "type": rec.get("type"),
                "provider": args.provider,
                "run": run,
                "asked_at": datetime.now().isoformat(timespec="seconds"),
                "answer": res["answer"],
                "references": res["references"],
                "latency_s": res["latency_s"],
                "ok": res["ok"],
                "error": res["error"],
                "sim_to_run1": similarity(rec.get("answer", ""), res["answer"]),
            }
            with open(out_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(record, ensure_ascii=False) + "\n")
            print(f"[{args.provider}] {n}/{total} {qid} run{run} ok={record['ok']} "
                  f"len={len(record['answer'])} sim={record['sim_to_run1']} "
                  f"{record['latency_s']}s", flush=True)
            time.sleep(0.5)
    return 0


if __name__ == "__main__":
    sys.exit(main())
