#!/usr/bin/env python3
"""B 方案扫描：以「与三家教师答案的一致度」为正确性代理。

为什么用代理
------------
teacher-v2 的 40 题题库**没有 gold 答案**（只有题型标签），无法判"对错"。
但每题有三家教师的独立回答——用"RAG 与三家的平均相似度"作为
"是否答到点子上"的代理，依据是多数投票假设（三家独立给出相似内容，
大概率触及真实答案）。

这不是"对 gold 的正确率"，是"与专业意见的吻合度"。两者不同，报告时须标注。

扫描变量
--------
RAG 检索池的构成：
    narrow : 仅该题所属厂商的文档
    medium : 该厂商 + 一个邻居
    wide   : 三家全部可用文档

指标
----
α      = Jaccard(RAG 引用, 该厂商助手引用)
sim(T) = 教师 T 的答案与另外两家答案的平均 bigram Jaccard
ΔP     = sim(RAG) − sim(最佳单教师)

用法：
    python3 eval_scan_b.py --docs docs-fact.jsonl
"""

import argparse
import json
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from rag import load_pool                     # noqa: E402
from strong_rag import StrongRAG              # noqa: E402


def bigrams(t):
    t = re.sub(r"[\s\u3000]+", "", t or "")
    t = re.sub(r"[，。、；：？！（）【】《》\"'—…·,.;:?!()\[\]<>]", "", t)
    return {t[i:i + 2] for i in range(len(t) - 1)} if len(t) > 1 else set()


def sim(a, b):
    x, y = bigrams(a), bigrams(b)
    if not x or not y:
        return 0.0
    return len(x & y) / len(x | y)


def load_fact():
    """8 道 fact 题 × 3 家的答案与引用。"""
    qs = defaultdict(dict)
    for prov in ("aliyun", "tencent", "huawei"):
        p = os.path.join(EXP, f"teacher-v2-{prov}.jsonl")
        if not os.path.exists(p):
            continue
        for line in open(p, encoding="utf-8"):
            r = json.loads(line)
            if r.get("type") != "fact" or not (r.get("answer") or "").strip():
                continue
            q = (r.get("question") or "").strip()
            refs = [x.get("url") if isinstance(x, dict) else x for x in (r.get("references") or [])]
            qs[q][prov] = {"ans": r["answer"], "refs": [u for u in refs if u]}
    return qs


def jaccard(a, b):
    a, b = set(a), set(b)
    return len(a & b) / len(a | b) if (a or b) else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", default=os.path.join(HERE, "docs-fact.jsonl"))
    ap.add_argument("--topk", type=int, default=6)
    ap.add_argument("--out", default=os.path.join(HERE, "scan-b-results.json"))
    a = ap.parse_args()

    pool = load_pool(a.docs, "all")
    if not pool:
        print("文档池为空")
        return 1
    avail = sorted({d["vendor"] for d in pool})
    print(f"池：{len(pool)} 篇，厂商 {avail}")

    qs = load_fact()
    print(f"fact 题：{len(qs)} 道（≥1 家有答案）\n")

    results = []
    for name in ("narrow", "medium", "wide"):
        rows = []
        for q, teachers in qs.items():
            if len(teachers) < 2:
                continue
            # 该题所属厂商：取引用数最多的一家作为 owner
            owner = max(teachers, key=lambda p: len(teachers[p]["refs"]))
            if name == "wide":
                docs = pool
            elif name == "narrow":
                docs = [d for d in pool if d["vendor"] == owner]
            else:
                others = [v for v in avail if v != owner]
                keep = {owner} | ({others[0]} if others else set())
                docs = [d for d in pool if d["vendor"] in keep]
            if len(docs) < 5:
                continue

            rag = StrongRAG(docs, a.topk)
            out = rag.answer(q)
            if not out["answer"]:
                continue

            # 正确性代理：RAG 与「其他家」答案的平均相似度
            others = [p for p in teachers if p != owner]
            sim_rag = sum(sim(out["answer"], teachers[p]["ans"]) for p in others) / len(others) if others else 0.0
            # 单教师基准：owner 与「其他家」的相似度
            sim_owner = sum(sim(teachers[owner]["ans"], teachers[p]["ans"]) for p in others) / len(others) if others else 0.0

            alpha = jaccard(teachers[owner]["refs"],
                            out["cited"] or out["refs"])

            rows.append({"q": q[:40], "owner": owner, "alpha": alpha,
                         "sim_rag": sim_rag, "sim_owner": sim_owner,
                         "dP": sim_rag - sim_owner,
                         "ans_rag": out["answer"][:200]})
            print(f"  [{name:>6}] {q[:34]:<34} α={alpha if alpha is None else round(alpha,3)} "
                  f"sim_rag={sim_rag:.3f} sim_owner={sim_owner:.3f} ΔP={sim_rag-sim_owner:+.3f}")

        if not rows:
            continue
        al = [r["alpha"] for r in rows if r["alpha"] is not None]
        res = {"pool": name, "n": len(rows),
               "alpha_mean": sum(al) / len(al) if al else None,
               "sim_rag": sum(r["sim_rag"] for r in rows) / len(rows),
               "sim_owner": sum(r["sim_owner"] for r in rows) / len(rows),
               "dP": sum(r["dP"] for r in rows) / len(rows),
               "detail": rows}
        results.append(res)
        print(f"  → [{name}] n={res['n']} ᾱ={res['alpha_mean']} ΔP̄={res['dP']:+.3f}\n")

    json.dump(results, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"→ {a.out}")
    print("\n=== 汇总 ===")
    print(f"{'池':<8}{'ᾱ':>8}{'sim(RAG)':>10}{'sim(教师)':>11}{'ΔP':>9}")
    for r in results:
        print(f"{r['pool']:<8}{(r['alpha_mean'] or 0):>8.3f}{r['sim_rag']:>10.3f}"
              f"{r['sim_owner']:>11.3f}{r['dP']:>+9.3f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
