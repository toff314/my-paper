# -*- coding: utf-8 -*-
"""阿里云批量提问：用 cloud-ai-cli 的握手/签名实现，自己解析累积式 SSE。"""
import json
import os
import re
import sys
import time

sys.path.insert(0, "/home/yuanwu/cspm/tools/cloud-ai-cli")
import cloud_ai_cli as C  # noqa: E402

SID = 57661261
OUT = "/home/yuanwu/cspm/.agents/runs/d4338914-e72f-491c-9371-6ec58bf1af37/work/ai-answers"
MARKERS = ["knowledge_llm_start", "检索到相关内容", "理解您的查询需求", "start"]
SUP = re.compile(r"<sup[^>]*>\s*\d+\s*</sup>", re.I)


def dedupe(x: str) -> str:
    """阿里云 SSE 是叠加式重发，剥掉重复的段首。"""
    for _ in range(80):
        head = x[:20]
        i = x.find(head, 1)
        if i == -1:
            return x
        x = x[i:]
    return x


def clean(t: str) -> str:
    for m in MARKERS:
        if m in t:
            t = t.split(m)[-1]
    return SUP.sub("", dedupe(t)).strip()


def ask(prompt: str):
    key, prov, cookie = C._resolve("aliyun", None)
    d = C._al_handshake(prompt, cookie, SID)
    url, payload = C._al_sse(d)
    r = C._al_session(cookie).post(url, headers=d["headers"], data=payload,
                                   stream=True, timeout=(10, 150))
    frames, refs, biz = [], [], None
    for line in r.iter_lines(decode_unicode=True):
        if not line or not line.startswith("data:"):
            continue
        raw = line[5:].strip()
        if not raw or raw == "[DONE]":
            continue
        try:
            obj = json.loads(raw)
        except json.JSONDecodeError:
            continue
        biz = obj.get("BizCode") or biz
        c = obj.get("MessageContent") or ""
        if c:
            frames.append(c)
        for h in (obj.get("Hits") or []):
            if isinstance(h, dict) and h.get("url"):
                refs.append({"title": h.get("title") or "", "url": h["url"]})
        if obj.get("BizCode") == "notLogin":
            break
        if frames and obj.get("Status") in C.AL_TERMINAL:
            break
    # 阿里云每帧是叠加重发，取最后一帧再去重
    text = frames[-1] if frames else ""
    return clean(text), refs, biz


if __name__ == "__main__":
    import csv
    CSV = "/home/yuanwu/cspm/.project/research/vecd/experiments/independent/out-120-3p/independent-annotate-C-steps.csv"
    rows = [r for r in csv.DictReader(open(CSV, encoding="utf-8-sig")) if r["厂商"] == "阿里云"]
    for r in rows:
        path = os.path.join(OUT, f"{r['id']}.json")
        if os.path.exists(path):
            print(f"{r['id']} skip", flush=True)
            continue
        t0 = time.time()
        try:
            ans, refs, biz = ask(r["题目"])
            obj = {"answer": ans, "references": refs, "_provider": "aliyun",
                   "_question": r["题目"], "_seconds": round(time.time() - t0, 1), "_biz": biz}
        except Exception as e:
            obj = {"answer": "", "references": [], "_provider": "aliyun",
                   "_question": r["题目"], "error": f"{type(e).__name__}: {e}"}
        json.dump(obj, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"{r['id']} {obj['_seconds']}s len={len(obj['answer'])} biz={obj.get('_biz')}", flush=True)
