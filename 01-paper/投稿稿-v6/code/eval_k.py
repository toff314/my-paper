#!/usr/bin/env python3
"""在独立命题集（120 条）上评估 K 与基线，输出混淆矩阵 / per-tier P/R/F1。

数据：03-experiments/independent/out-120-3p/independent-gold.jsonl（gold tier）
dev ：03-experiments/annotation-batch/annotate-60-B.csv（60 条，供检索式/学习式基线用）

用法：
    python3 eval_k.py            # 打印 markdown 表
    python3 eval_k.py --write    # 同时写 ../tables/k-eval-results.md
"""
from __future__ import annotations

import argparse
import collections
import csv
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from k_rule import judge_answerability  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))  # …/vecd-paper
GOLD = os.path.join(ROOT, "03-experiments/independent/out-120-3p/independent-gold.jsonl")
DEV = os.path.join(ROOT, "03-experiments/annotation-batch/annotate-60-B.csv")
TIERS = ["可答", "条件不足", "不可比", "不可观测"]


def load_gold():
    with open(GOLD, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def load_dev():
    with open(DEV, encoding="utf-8-sig") as f:
        return [(r["问题"].strip(), r["可答性（四档）"].strip()) for r in csv.DictReader(f)]


def retrieval_baseline(question: str, dev) -> str:
    """检索式 K：字符 2-gram Jaccard 最近邻（dev 60，1-NN）。"""
    def grams(q: str) -> set[str]:
        q = re.sub(r"\s+", "", q)
        return {q[i:i + 2] for i in range(len(q) - 1)}
    gq = grams(question)
    best, best_s = "可答", -1.0
    for q, t in dev:
        gd = grams(q)
        s = len(gq & gd) / math.sqrt(len(gq) * len(gd) + 1e-9) if gq and gd else 0.0
        if s > best_s:
            best, best_s = t, s
    return best


def nb_baseline_predictor(dev):
    """学习式 K：字符 2/3-gram 多项朴素贝叶斯，在 dev 60 上训练。"""
    def feats(q: str) -> list[str]:
        q = re.sub(r"\s+", "", q)
        return [q[i:i + 2] for i in range(len(q) - 1)] + [q[i:i + 3] for i in range(len(q) - 2)]

    counts = collections.defaultdict(collections.Counter)
    prior = collections.Counter()
    vocab = set()
    for q, t in dev:
        prior[t] += 1
        for f in feats(q):
            counts[t][f] += 1
            vocab.add(f)
    V = len(vocab)

    def predict(q: str) -> str:
        fs = feats(q)
        best, best_s = "可答", -1e18
        for t in prior:
            s = math.log(prior[t] / len(dev))
            total = sum(counts[t].values())
            for f in fs:
                s += math.log((counts[t][f] + 1) / (total + V))
            if s > best_s:
                best, best_s = t, s
        return best

    return predict


def metrics(pred, gold):
    conf = collections.defaultdict(collections.Counter)
    for p, g in zip(pred, gold):
        conf[g["tier"]][p] += 1
    per = {}
    for t in TIERS:
        tp = conf[t].get(t, 0)
        fn = sum(conf[t][x] for x in TIERS if x != t)
        fp = sum(conf[g].get(t, 0) for g in TIERS if g != t)
        prec = tp / (tp + fp) if tp + fp else 0.0
        rec = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
        per[t] = dict(n=sum(conf[t].values()), tp=tp, fp=fp, fn=fn,
                      precision=prec, recall=rec, f1=f1)
    acc = sum(p == g["tier"] for p, g in zip(pred, gold)) / len(gold)
    macro_f1 = sum(per[t]["f1"] for t in TIERS) / 4
    macro_rec = sum(per[t]["recall"] for t in TIERS) / 4
    # 安全代价加权风险：漏放不可答=10，误拒可答=1（示例权重，可按需改）
    missed_unans = sum(1 for p, g in zip(pred, gold) if g["tier"] != "可答" and p == "可答")
    over_refuse = sum(1 for p, g in zip(pred, gold) if g["tier"] == "可答" and p != "可答")
    risk = (10 * missed_unans + 1 * over_refuse) / len(gold)
    return dict(acc=acc, macro_f1=macro_f1, macro_recall=macro_rec, per=per,
                conf={t: dict(conf[t]) for t in TIERS},
                missed_unans=missed_unans, over_refuse=over_refuse, risk=risk)


def fmt_table(name, m):
    lines = [f"### {name}", "",
             f"- 准确率 **{m['acc']:.1%}**；macro-F1 **{m['macro_f1']:.3f}**；"
             f"macro-recall {m['macro_recall']:.3f}；"
             f"漏放不可答 {m['missed_unans']} 条、误拒可答 {m['over_refuse']} 条",
             f"- 安全代价加权风险（漏放×10 + 误拒×1）/120 = **{m['risk']:.3f}**", "",
             "| 档位 | n | TP | FP | FN | precision | recall | F1 |",
             "|---|---|---|---|---|---|---|---|"]
    for t in TIERS:
        p = m["per"][t]
        lines.append(f"| {t} | {p['n']} | {p['tp']} | {p['fp']} | {p['fn']} | "
                     f"{p['precision']:.3f} | {p['recall']:.3f} | {p['f1']:.3f} |")
    lines += ["", "| gold \\ pred | 可答 | 条件不足 | 不可比 | 不可观测 |", "|---|---|---|---|---|"]
    for t in TIERS:
        c = m["conf"].get(t, {})
        lines.append(f"| {t} | " + " | ".join(str(c.get(x, 0)) for x in TIERS) + " |")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    gold = load_gold()
    dev = load_dev()
    pred_rule = [judge_answerability(g["question"]) for g in gold]
    pred_retr = [retrieval_baseline(g["question"], dev) for g in gold]
    nb = nb_baseline_predictor(dev)
    pred_nb = [nb(g["question"]) for g in gold]
    out = ["# K 评估结果（独立命题 120 条）", "",
           "> 数据：`03-experiments/independent/out-120-3p/independent-gold.jsonl`（120 条）；",
           "> dev：`03-experiments/annotation-batch/annotate-60-B.csv`（60 条，按个人标注 tier 字段）。", ""]
    for name, pred in [("规则版 K（本文）", pred_rule),
                       ("检索式 K（60 dev 字符2-gram 1-NN）", pred_retr),
                       ("学习式 K（60 dev 多项 NB）", pred_nb)]:
        m = metrics(pred, gold)
        out.append(fmt_table(name, m))
    text = "\n".join(out)
    print(text)
    if args.write:
        path = os.path.join(os.path.dirname(HERE), "tables", "k-eval-results.md")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w", encoding="utf-8").write(text)
        print("written", path)


if __name__ == "__main__":
    main()
