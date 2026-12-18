#!/usr/bin/env python3
"""阶段 2-3：BM25 索引 + 抽取式 RAG 教师。

设计约束：
- 不依赖分词器（jieba 在 Python 3.14 不可用）→ 用字符 bigram 索引，中文友好
- 不调用任何 LLM → 确定性、可复现、零成本
- 输出的"答案"是检索到的最相关原文段落，引用是其 URL

用法：
    python3 rag.py --docs docs.jsonl --query "阿里云 OSS 支持哪几种存储类型"
    python3 rag.py --docs docs.jsonl --pool aliyun --query "..."
"""

import argparse
import json
import math
import os
import re
from collections import Counter, defaultdict


def grams(text, n=2):
    """字符 n-gram（去空白与标点）。"""
    t = re.sub(r"[\s\u3000]+", "", text or "")
    t = re.sub(r"[，。、；：？！（）【】《》\"'—…·,.;:?!()\[\]<>]", "", t)
    if len(t) < n:
        return [t] if t else []
    return [t[i:i + n] for i in range(len(t) - n + 1)]


class BM25:
    def __init__(self, docs, k1=1.5, b=0.75):
        self.docs = docs
        self.k1, self.b = k1, b
        self.tf = []
        self.len = []
        df = Counter()
        for d in docs:
            g = Counter(grams(d["text"]))
            self.tf.append(g)
            self.len.append(sum(g.values()))
            for k in g:
                df[k] += 1
        self.n = len(docs)
        self.avg = sum(self.len) / self.n if self.n else 1
        self.idf = {k: math.log(1 + (self.n - v + 0.5) / (v + 0.5)) for k, v in df.items()}

    def search(self, query, topk=5):
        q = Counter(grams(query))
        scores = []
        for i, tf in enumerate(self.tf):
            s = 0.0
            dl = self.len[i] or 1
            for g in q:
                if g not in tf:
                    continue
                f = tf[g]
                s += self.idf.get(g, 0) * f * (self.k1 + 1) / (
                    f + self.k1 * (1 - self.b + self.b * dl / self.avg))
            if s > 0:
                scores.append((s, i))
        scores.sort(reverse=True)
        return scores[:topk]


def split_paragraphs(text, max_len=400):
    """按句切块，保留到 max_len，块内是连续原文。"""
    sents = re.split(r"(?<=[。！？；])", text)
    out, cur = [], ""
    for s in sents:
        if len(cur) + len(s) <= max_len:
            cur += s
        else:
            if cur:
                out.append(cur)
            cur = s[:max_len]
    if cur:
        out.append(cur)
    return out


def build_chunks(docs):
    chunks = []
    for d in docs:
        for p in split_paragraphs(d["text"]):
            if len(p) >= 30:            # 太短的块不入索引
                chunks.append({"url": d["url"], "vendor": d["vendor"],
                               "kind": d.get("kind", "full"), "text": p})
    return chunks


def load_pool(path, pool=None):
    docs = [json.loads(l) for l in open(path, encoding="utf-8")]
    if pool and pool != "all":
        keep = pool.split(",")
        docs = [d for d in docs if d["vendor"] in keep]
    return docs


class RagTeacher:
    def __init__(self, docs):
        self.docs = docs
        self.chunks = build_chunks(docs)
        self.bm25 = BM25(self.chunks)

    def answer(self, question, topk=5):
        hits = self.bm25.search(question, topk)
        if not hits:
            return {"answer": "", "refs": [], "score": 0.0}
        # 答案 = 得分最高块；引用 = 命中块的 url 去重
        best_i = hits[0][1]
        refs = []
        for _, i in hits:
            u = self.chunks[i]["url"]
            if u not in refs:
                refs.append(u)
        return {"answer": self.chunks[best_i]["text"], "refs": refs,
                "score": hits[0][0], "hit_vendors": sorted({self.chunks[i]["vendor"] for _, i in hits})}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs.jsonl"))
    ap.add_argument("--pool", default="all", help="all 或逗号分隔的 vendor 名")
    ap.add_argument("--query", required=True)
    ap.add_argument("--topk", type=int, default=5)
    a = ap.parse_args()

    docs = load_pool(a.docs, a.pool)
    t = RagTeacher(docs)
    print(f"池：{a.pool} | {len(docs)} 篇 → {len(t.chunks)} 块")
    r = t.answer(a.query, a.topk)
    print(f"\n问题：{a.query}")
    print(f"得分 {r['score']:.2f} | 命中厂商 {r.get('hit_vendors')}")
    print(f"\n答案（原文段落）：\n  {r['answer'][:400]}")
    print(f"\n引用 {len(r['refs'])} 条：")
    for u in r["refs"]:
        print("  " + u)


if __name__ == "__main__":
    main()
