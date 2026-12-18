#!/usr/bin/env python3
"""强 RAG：BM25 检索 + Kimi K2.6 生成（受约束于给定材料）。

为什么需要生成端
----------------
抽取式 RAG（直接返回原文段落）的答案质量上限很低：段落里通常混着多个信息点，
而 gold 只关心其中一个关键值。实验若用弱 RAG，p_m < p_1，ΔP 恒为负——
那是"RAG 太弱"，不是"定理被验证"。

因此本脚本用 Kimi K2.6 做生成，但施加三条约束：
  1. 只依据给定材料回答，材料外的一律说"材料未提供"
  2. 必须标注引用编号（便于回推到 URL，用于算 α）
  3. 不要求完整长答，只要给出关键结论

用法：
    python3 strong_rag.py --query "..." --pool all --topk 8
"""

import argparse
import json
import os
import re
import time
import urllib.error
import urllib.request

from rag import BM25, build_chunks, load_pool

HERE = os.path.dirname(os.path.abspath(__file__))

SYSTEM = """你是云安全文档助手。你只能使用【材料】中给出的内容回答问题。

硬约束：
1. 材料里没有的信息，直接回答「材料未提供」，不要用你的常识补全。
2. 回答要简短，先给结论（关键数值/名称），再给一句依据。
3. 在引用到的句子后用 [编号] 标注来源，编号对应材料序号。
4. 如果材料之间互相矛盾，指出矛盾而不是选一个。"""


def call_ollama(prompt, model=None, timeout=150):
    """本地 ollama 后端（Kimi 周额度耗尽时的替代）。"""
    model = model or os.environ.get("OLLAMA_MODEL", "deepseek-r1:7b")
    body = {"model": model, "prompt": prompt, "stream": False,
            "options": {"temperature": 0.1, "num_predict": 500}}
    req = urllib.request.Request("http://localhost:11434/api/generate",
                                 data=json.dumps(body).encode(),
                                 headers={"content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        txt = json.loads(r.read()).get("response", "").strip()
    # 去掉 deepseek-r1 的思考块
    return re.sub(r"<think>.*?</think>", "", txt, flags=re.S).strip()


BACKEND = os.environ.get("RAG_BACKEND", "kimi")


def call_kimi(prompt, max_tokens=800, retry=2):
    base = os.environ["ANTHROPIC_BASE_URL"].rstrip("/")
    key = os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN")
    body = {"model": os.environ.get("ANTHROPIC_MODEL", "k2.6"),
            "max_tokens": max_tokens,
            "system": SYSTEM,
            "messages": [{"role": "user", "content": prompt}]}
    req = urllib.request.Request(
        base + "/v1/messages", data=json.dumps(body).encode(),
        headers={"content-type": "application/json", "x-api-key": key,
                 "anthropic-version": "2023-06-01"})
    last = None
    for i in range(retry + 3):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                d = json.loads(r.read())
                return "".join(b.get("text", "") for b in d.get("content", [])
                               if isinstance(b, dict) and b.get("type") == "text").strip()
        except urllib.error.HTTPError as e:
            last = e
            if e.code == 429:                     # 限流：指数退避
                wait = 15 * (i + 1)
                print(f"    [429] 等待 {wait}s 重试", flush=True)
                time.sleep(wait)
                continue
            time.sleep(3 + i * 2)
        except Exception as e:
            last = e
            time.sleep(3 + i * 2)
    raise RuntimeError(f"Kimi 调用失败: {last}")


class StrongRAG:
    def __init__(self, docs, topk=8):
        self.chunks = build_chunks(docs)
        self.bm25 = BM25(self.chunks)
        self.topk = topk

    def answer(self, question):
        hits = self.bm25.search(question, self.topk)
        if not hits:
            return {"answer": "", "refs": [], "cited": [], "score": 0.0}
        mat, urls = [], []
        for n, (sc, i) in enumerate(hits, 1):
            c = self.chunks[i]
            mat.append(f"[{n}] （{c['vendor']}）{c['text'][:600]}")
            urls.append(c["url"])
        prompt = ("【材料】\n" + "\n\n".join(mat) +
                  f"\n\n【问题】{question}\n\n请按上述约束作答。")
        ans = (call_ollama(prompt) if BACKEND == "ollama" else call_kimi(prompt))

        # 解析引用编号 → URL
        cited_nums = sorted({int(x) for x in re.findall(r"\[(\d+)\]", ans) if 1 <= int(x) <= len(urls)})
        cited = [urls[n - 1] for n in cited_nums]
        return {"answer": ans, "refs": urls, "cited": cited,
                "score": hits[0][0], "models": [self.chunks[i]["vendor"] for _, i in hits]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", default=os.path.join(HERE, "docs.jsonl"))
    ap.add_argument("--pool", default="all")
    ap.add_argument("--query", required=True)
    ap.add_argument("--topk", type=int, default=8)
    a = ap.parse_args()

    docs = load_pool(a.docs, a.pool)
    r = StrongRAG(docs, a.topk)
    print(f"池 {a.pool}：{len(docs)} 篇 → {len(r.chunks)} 块")
    out = r.answer(a.query)
    print(f"\n问题：{a.query}\n")
    print(f"答案：\n{out['answer'][:600]}\n")
    print(f"检索到 {len(out['refs'])} 篇，模型引用 {len(out['cited'])} 篇：")
    for u in out["cited"]:
        print("  " + u)


if __name__ == "__main__":
    main()
