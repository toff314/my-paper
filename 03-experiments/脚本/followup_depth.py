"""深度追问一层：对 40 道题的每条首轮答案派生 1 条追问，问同一教师。

目的（对应「深度优先」路线）：
    验证"追问是否把知识边界往外推"——用同一批题目的首轮 vs 追问轮对比，
    量化答案长度、引用数、实体数、跨厂商引用的变化。

设计：
- 追问来源复用 selflearn.derive_followups（证据缺口 > 条件展开 > 实体定义）；
- 空答案题（华为云大量）无内容可派生，记为 skipped；
- 追问继承首轮的"不访问账号资源"约束，避免触发账号级查询；
- 输出 teacher-v2-followup-<provider>.jsonl，字段与首轮对齐便于合并统计。
"""

import argparse
import json
import os
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import selflearn as sl  # noqa: E402

GUARD = "在只依据公开文档、不访问我账号任何资源的前提下回答："


def load_round1(provider: str) -> list[dict]:
    path = os.path.join(HERE, f"teacher-v2-{provider}.jsonl")
    if not os.path.exists(path):
        raise SystemExit(f"缺少首轮数据：{path}")
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="深度追问一层")
    parser.add_argument("--provider", required=True, choices=["aliyun", "tencent", "huawei"])
    parser.add_argument("--timeout", type=int, default=180)
    args = parser.parse_args(argv)

    out_path = os.path.join(HERE, f"teacher-v2-followup-{args.provider}.jsonl")
    done: set[str] = set()
    if os.path.exists(out_path):
        with open(out_path, encoding="utf-8") as f:
            for line in f:
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if rec.get("ok"):
                    done.add(rec["question_id"])

    round1 = load_round1(args.provider)
    print(f"[{args.provider}] 首轮 {len(round1)} 条，追问已完成 {len(done)} 条 → {out_path}",
          flush=True)

    for idx, rec in enumerate(round1, 1):
        qid = rec["question_id"]
        if qid in done:
            continue
        if not rec.get("ok") or not (rec.get("answer") or "").strip():
            with open(out_path, "a", encoding="utf-8") as f:
                f.write(json.dumps({
                    "question_id": qid, "type": rec.get("type"),
                    "provider": args.provider, "ok": False,
                    "skipped": "首轮无答案，无法派生追问",
                    "asked_at": datetime.now().isoformat(timespec="seconds"),
                }, ensure_ascii=False) + "\n")
            print(f"[{args.provider}] {idx}/{len(round1)} {qid} 跳过（首轮无答案）", flush=True)
            continue

        derived = sl.derive_followups(rec["answer"], rec.get("references") or [],
                                      known=set(), max_n=1)
        if not derived:
            print(f"[{args.provider}] {idx}/{len(round1)} {qid} 未派生到追问，跳过", flush=True)
            continue
        item = derived[0]
        # 注入原题上下文：追问文本只提文档标题时，教师缺少产品/厂商实体，
        # 回答会更泛化。注意：华为云追问轮曾全部空答，事后确认是 Cookie 失效
        # （服务不可用），**不是**句式问题——不要把这个现象误归因为模型行为。
        raw_q = (rec.get("question") or "").replace(GUARD, "").strip()
        context = raw_q[:50]
        question = GUARD + (f"承接上一个问题「{context}」：" if context else "") + item["question"]
        result = sl.ask(args.provider, question, timeout=args.timeout)
        ents = sl.extract_entities(result["answer"])
        first_ents = set(rec.get("entities_new") or [])
        record = {
            "question_id": qid,
            "type": rec.get("type"),
            "provider": args.provider,
            "asked_at": datetime.now().isoformat(timespec="seconds"),
            "question": item["question"],
            "basis": item["basis"],
            "derived_from": item["from"],
            "answer": result["answer"],
            "references": result["references"],
            "latency_s": result["latency_s"],
            "ok": result["ok"],
            "error": result["error"],
            "entities_total": len(ents),
            "round1_answer_chars": len(rec.get("answer") or ""),
            "round1_refs": len(rec.get("references") or []),
            "round1_entities": len(first_ents),
        }
        with open(out_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
        print(f"[{args.provider}] {idx}/{len(round1)} {qid} {item['basis']} "
              f"ok={record['ok']} len={len(record['answer'])} "
              f"refs={len(record['references'])} {record['latency_s']}s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
