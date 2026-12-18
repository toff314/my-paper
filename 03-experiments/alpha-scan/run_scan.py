#!/usr/bin/env python3
"""阶段 4-5：α 扫描与评测。

α 的测法（关键）
----------------
定理 4：ΔP ≤ α(p_m − p_1)，其中
    - 教师 1 = 某厂商的云助手（其引用集合 R1）
    - 教师 2 = RAG（其引用集合 R2，来自我们构造的文档池）
    - α = |R1 ∩ R2| / |R1 ∪ R2|（两教师证据重叠）
    - ΔP = 精度(融合) − 精度(教师 1)

**扫描变量**：RAG 的检索池构成。池越窄、越贴近教师 1 的引用，α 越高。

三种池配置：
    narrow : 仅该题所属厂商的文档
    medium : 该厂商 + 一个邻居
    wide   : 三家全部

预期：α 随池扩大而下降；若定理成立，ΔP 应随 α 上升（在 p_m > p_1 时）。

用法：
    python3 run_scan.py --docs docs.jsonl
"""

import argparse
import json
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))     # 为了 import gold_eval

from gold_eval import key_values, hit          # noqa: E402
from rag import RagTeacher, load_pool          # noqa: E402

CN = {"aliyun": "阿里云", "tencent": "腾讯云", "huawei": "华为云"}


def judge(gold, ans):
    """与 §7.3 一致的判定：严格 / 宽松。"""
    kv = key_values(gold.get("gold_answer", ""))
    wv = key_values(gold.get("common_wrong_answer", ""))

    def pure(vals, kind):
        return [x for x in vals if x not in kv[kind]
                and not any(x in k and x != k for k in kv[kind])]

    hk, hw = hit(kv, ans or ""), hit(wv, ans or "")
    hw["num"] = pure(hw["num"], "num")
    hw["en"] = pure(hw["en"], "en")
    if not (ans or "").strip():
        return "空答案"
    if hw["num"] or hw["en"]:
        return "答错"
    if hk["num"] or hk["en"] or len(hk["cn"]) >= 1:
        return "正确"
    return "未覆盖"


def jaccard(a, b):
    a, b = set(a), set(b)
    if not a and not b:
        return None
    return len(a & b) / len(a | b)


def load_gold():
    """40 道 gold 题 + 三家教师的回答与引用。"""
    exp = os.path.dirname(HERE)
    byg = defaultdict(dict)
    for prov in ("aliyun", "tencent", "huawei"):
        p = os.path.join(exp, f"gold-eval-{prov}.jsonl")
        if not os.path.exists(p):
            continue
        for line in open(p, encoding="utf-8"):
            r = json.loads(line)
            byg[r["gold_id"]][prov] = r
    return {k: v for k, v in byg.items() if len(v) >= 2}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", default=os.path.join(HERE, "docs.jsonl"))
    ap.add_argument("--out", default=os.path.join(HERE, "scan-results.json"))
    a = ap.parse_args()

    pool_all = load_pool(a.docs, "all")
    if not pool_all:
        print("文档池为空，先跑 fetch_docs.py")
        return 1
    avail = sorted({d["vendor"] for d in pool_all})
    print(f"文档池：{len(pool_all)} 篇，厂商 {avail}")

    golds = load_gold()
    print(f"gold 题：{len(golds)} 道（≥2 家有回答）\n")

    results = []
    for name, spec in (
        ("narrow", None),            # 仅题目所属厂商
        ("medium", None),            # 该厂商 + 邻居
        ("wide", "all"),             # 三家全部
    ):
        rows = []
        for gid, teachers in golds.items():
            gold = list(teachers.values())[0]
            owner = next((p for p, r in teachers.items()
                          if r.get("gold_vendor") == CN[p]), None)
            if owner is None:
                continue

            # 构造该配置下的 RAG 池
            if spec == "all":
                docs = pool_all
            elif name == "narrow":
                docs = [d for d in pool_all if d["vendor"] == owner]
            else:                     # medium：owner + 任一其他
                others = [v for v in avail if v != owner]
                keep = {owner} | ({others[0]} if others else set())
                docs = [d for d in pool_all if d["vendor"] in keep]
            if len(docs) < 5:
                continue

            rag = RagTeacher(docs)
            rag_out = rag.answer(gold["question"])
            rag_ans = rag_out["answer"]

            t1 = teachers[owner]                       # 教师 1 = 该厂商助手
            refs1 = [x.get("url") if isinstance(x, dict) else x for x in (t1.get("references") or [])]
            refs1 = [u for u in refs1 if u]
            alpha = jaccard(refs1, rag_out["refs"])

            v_rag = judge(gold, rag_ans)
            v_t1 = judge(gold, t1.get("answer", ""))
            # 融合：取引用更全的一段（模拟"按证据拼合"）
            merged_ans = t1.get("answer", "") + "\n" + rag_ans
            v_fuse = judge(gold, merged_ans)

            rows.append({"gold_id": gid, "owner": owner, "alpha": alpha,
                         "rag": v_rag, "single": v_t1, "fused": v_fuse,
                         "n_refs_teacher": len(refs1), "n_refs_rag": len(rag_out["refs"])})

        if not rows:
            continue
        n = len(rows)
        alphas = [r["alpha"] for r in rows if r["alpha"] is not None]
        acc = lambda k: sum(1 for r in rows if r[k] == "正确") / n
        loose = lambda k: sum(1 for r in rows if r[k] in ("正确", "未覆盖")) / n
        res = {"pool": name, "n": n,
               "alpha_mean": sum(alphas) / len(alphas) if alphas else None,
               "acc_rag": acc("rag"), "acc_single": acc("single"), "acc_fused": acc("fused"),
               "loose_rag": loose("rag"), "loose_single": loose("single"), "loose_fused": loose("fused"),
               "dP_strict": acc("fused") - acc("single"),
               "dP_loose": loose("fused") - loose("single")}
        results.append(res)
        print(f"[{name:>6}] n={n:<3} α={res['alpha_mean']:.3f}  "
              f"精度 单教师 {res['acc_single']*100:.0f}% / RAG {res['acc_rag']*100:.0f}% / 融合 {res['acc_fused']*100:.0f}%  "
              f"ΔP={res['dP_strict']*100:+.0f}pp")

    json.dump(results, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"\n→ {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
