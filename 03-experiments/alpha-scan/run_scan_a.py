#!/usr/bin/env python3
"""A 方案：定向抓 gold 题的引用文档 → 强 RAG 作答 → 用 gold 判对错 → 算 α 与 ΔP。

与 B 方案的关键区别
------------------
B 用「与教师答案的相似度」当正确性代理，而论文本身论证了教师不可比，
用教师当标尺是自相矛盾的。A 方案用 **gold 答案**判对错，标尺独立。

流程
----
1. 读 gold-urls-*.jsonl（含每题教师引用的完整 URL）
2. 抓这些 URL 的正文（阿里/腾讯可抓，华为伪文档）
3. 对每题构造三种池：narrow(仅该厂商) / medium(+邻居) / wide(全部)
4. 强 RAG（Kimi）作答，用 gold 关键值判定
5. α = Jaccard(RAG 引用, 教师引用)，ΔP = acc(RAG) − acc(教师)

用法：
    python3 run_scan_a.py --fetch        # 先抓文档
    python3 run_scan_a.py --scan         # 再跑扫描
"""

import argparse
import json
import os
import sys
import time
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, EXP)

import fetch_docs as F                       # noqa: E402
from gold_eval import key_values, hit        # noqa: E402
from rag import build_chunks, load_pool, BM25  # noqa: E402

CN = {"aliyun": "阿里云", "tencent": "腾讯云", "huawei": "华为云"}
DOCS = os.path.join(HERE, "docs-gold.jsonl")


# ---------- 步骤 1：抓文档 ----------

def load_gold_urls():
    out = defaultdict(dict)
    for prov in ("aliyun", "tencent", "huawei"):
        p = os.path.join(HERE, f"gold-urls-{prov}.jsonl")
        if not os.path.exists(p):
            continue
        for line in open(p, encoding="utf-8"):
            r = json.loads(line)
            if r.get("ok"):
                out[r["gold_id"]][prov] = r
    return out


def fetch_docs(limit=0):
    g = load_gold_urls()
    urls = {}
    for gid, provs in g.items():
        for prov, r in provs.items():
            for u in r["references"]:
                urls[u.split("#")[0].rstrip("/")] = prov
    print(f"待抓 {len(urls)} 个 URL（来自 {len(g)} 道题）")
    if limit:
        urls = dict(list(urls.items())[:limit])

    f = open(DOCS, "w", encoding="utf-8")
    last = defaultdict(float)
    ok = defaultdict(int)
    ps = defaultdict(int)
    for i, (u, prov) in enumerate(urls.items(), 1):
        vendor = "other"
        for v, d in F.VENDOR_DOMAIN.items():
            if u.split("/")[2].endswith(d):
                vendor = v
        if vendor == "other":
            continue
        if vendor == "huawei":
            rec = {"url": u, "vendor": vendor, "text": F.pseudo_doc(u, vendor), "kind": "pseudo"}
            ps[vendor] += 1
        else:
            w = 0.3 - (time.time() - last[vendor])
            if w > 0:
                time.sleep(w)
            try:
                html, _ = F.fetch(u)
                last[vendor] = time.time()
                text = F.extract_text(html, vendor)
                if len(text) < 300:
                    raise ValueError("short")
                rec = {"url": u, "vendor": vendor, "text": text, "kind": "full"}
                ok[vendor] += 1
            except Exception:
                last[vendor] = time.time()
                rec = {"url": u, "vendor": vendor, "text": F.pseudo_doc(u, vendor), "kind": "pseudo"}
                ps[vendor] += 1
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        f.flush()
        if i % 10 == 0:
            print(f"  {i}/{len(urls)}", flush=True)
    f.close()
    print(f"正文：{dict(ok)} | 伪文档：{dict(ps)} → {DOCS}")


# ---------- 步骤 2：扫描 ----------

def judge(gold_ans, wrong_ans, ans):
    kv, wv = key_values(gold_ans), key_values(wrong_ans or "")

    def pure(vals, kind):
        return [x for x in vals if x not in kv[kind]
                and not any(x in k and x != k for k in kv[kind])]

    hk, hw = hit(kv, ans or ""), hit(wv, ans or "")
    hw["num"] = pure(hw["num"], "num")
    hw["en"] = pure(hw["en"], "en")
    if not (ans or "").strip():
        return "空"
    if hw["num"] or hw["en"]:
        return "答错"
    if hk["num"] or hk["en"] or len(hk["cn"]) >= 1:
        return "正确"
    return "未覆盖"


def jac(a, b):
    a, b = set(a), set(b)
    return len(a & b) / len(a | b) if (a | b) else None


def scan(topk=6):
    from strong_rag import StrongRAG
    pool = load_pool(DOCS, "all")
    if not pool:
        print("先跑 --fetch")
        return
    avail = sorted({d["vendor"] for d in pool})
    print(f"池 {len(pool)} 篇，厂商 {avail}")

    g = load_gold_urls()
    results = []
    for cfg in ("narrow", "medium", "wide"):
        rows = []
        for gid, provs in g.items():
            owner = next(iter(provs))
            t = provs[owner]
            gold_ans = t.get("gold_answer", "")
            if not gold_ans:
                continue
            if cfg == "wide":
                docs = pool
            elif cfg == "narrow":
                docs = [d for d in pool if d["vendor"] == owner]
            else:
                others = [v for v in avail if v != owner]
                keep = {owner} | ({others[0]} if others else set())
                docs = [d for d in pool if d["vendor"] in keep]
            if len(docs) < 5:
                continue
            rag = StrongRAG(docs, topk)
            out = rag.answer(t["question"])
            if not out["answer"]:
                continue
            v_rag = judge(gold_ans, "", out["answer"])
            v_t = judge(gold_ans, "", t.get("answer", ""))
            a = jac(t["references"], out["cited"] or out["refs"])
            rows.append({"gid": gid, "owner": owner, "alpha": a,
                         "rag": v_rag, "teacher": v_t})
        if not rows:
            continue
        n = len(rows)
        al = [r["alpha"] for r in rows if r["alpha"] is not None]
        acc = lambda k: sum(1 for r in rows if r[k] == "正确") / n
        res = {"cfg": cfg, "n": n, "alpha": sum(al) / len(al) if al else None,
               "acc_rag": acc("rag"), "acc_teacher": acc("teacher"),
               "dP": acc("rag") - acc("teacher"), "detail": rows}
        results.append(res)
        print(f"[{cfg:>6}] n={n} α={res['alpha']} RAG {res['acc_rag']*100:.0f}% "
              f"教师 {res['acc_teacher']*100:.0f}% ΔP={res['dP']*100:+.0f}pp")
    json.dump(results, open(os.path.join(HERE, "scan-a-results.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--scan", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    if a.fetch:
        fetch_docs(a.limit)
    if a.scan:
        scan()


if __name__ == "__main__":
    main()
