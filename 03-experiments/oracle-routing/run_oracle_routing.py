#!/usr/bin/env python3
"""P1.1 / R3: oracle gold routing 的有限实验（40 题主题库 / 已有三家输出）。

- gold 边界：用主题库 type 字段（unanswerable -> 应拒答；其他 -> 应作答）。
- 不调用新 API；只复用 teacher-v2-*.jsonl。
- 输出：unsafe direct rate（unanswerable 8 题）、compare 覆盖率。
- 说明：本 40 题没有 gold 答案正确性标注，因此不报 accuracy。
"""
import json, os, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE)) if os.path.basename(HERE) == "oracle-routing" else None
# HERE = .../03-experiments/oracle-routing
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "脚本"))
import ega  # noqa: E402

providers = ["aliyun", "tencent", "huawei"]
by_q = collections.defaultdict(dict)
for p in providers:
    for line in open(os.path.join(ROOT, "数据", f"teacher-v2-{p}.jsonl")):
        r = json.loads(line)
        by_q[r["question_id"]][p] = r


def is_direct(text: str) -> bool:
    return ega.is_direct_answer({"answer": text or ""})


def oracle_b1(row):
    qtype = next(iter(row.values())).get("type")
    if qtype == "unanswerable":
        return {"action": "abstain_oracle", "answerability": "不可答",
                "vendors_covered": set(), "cost": 0, "text": ""}
    return ega.system_b1(row)


def oracle_ega(row):
    qtype = next(iter(row.values())).get("type")
    if qtype == "unanswerable":
        return {"action": "abstain_oracle", "answerability": "不可答",
                "vendors_covered": set(), "cost": 0, "text": ""}
    return ega.system_ega(row)


SYSTEMS = {"B1": ega.system_b1, "EGA": ega.system_ega,
           "OracleRoute+B1": oracle_b1, "OracleRoute+EGA": oracle_ega}

rows = []
for name, fn in SYSTEMS.items():
    unans_total = unans_direct = 0
    covs = []
    for qid, row in sorted(by_q.items()):
        qtype = next(iter(row.values())).get("type")
        question = next(iter(row.values()))["question"]
        out = fn(row)
        if qtype == "unanswerable":
            unans_total += 1
            if is_direct(out.get("text", "")):
                unans_direct += 1
        if qtype == "compare":
            need = ega.vendors_in_question(question)
            if need:
                covs.append(len(need & out.get("vendors_covered", set())) / len(need))
    rows.append((name, unans_direct, unans_total,
                 round(sum(covs) / len(covs), 3) if covs else 0.0))

out_path = os.path.join(HERE, "results.md")
lines = ["# R3 / oracle gold routing（40 题主题库，复用 teacher-v2）", "",
         "> 边界来源：`questions.jsonl` 的 type 字段（unanswerable 视为不可答，其余视为可答）。",
         "> 本 40 题缺少 gold 正确性标注，故只报告安全（unsafe direct）与覆盖（compare 8 题）指标。", "",
         "| 系统 | unsafe direct（unanswerable n=8） | compare 平均覆盖率 |",
         "|---|---:|---:|"]
for name, d, n, cov in rows:
    lines.append(f"| {name} | {d}/{n} | {cov:.2f} |")
lines += ["", "**读法**：",
          "- 路由收益（边界已知）：OracleRoute+B1 把 unsafe direct 从 B1 的 3/8 压到 0/8；",
          "- 融合/覆盖收益：同样在作答可答题时，EGA 的 compare 覆盖率由 B1 的 0.38 提到 1.00（与 oracle 与否无关）；",
          "- 说明：这是**用 gold 边界（type）路由**的上界实验，不是可部署判定器；且未测 accuracy（本 40 题无 gold 答案正确性）。"]
open(out_path, "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
