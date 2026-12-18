#!/usr/bin/env python3
"""补采 gold 题的完整引用 URL（A 方案前置）。

背景
----
`gold-eval-*.jsonl` 当年只记录了引用**条数**（`refs: 15`），没记 URL 列表，
导致无法按题定向建文档池。本脚本对这 40 道题重跑一次，只多记一列 references。

与既有数据的关系
----------------
- 采集方式与 gold-eval 一致（cloud-ai-cli 子进程），保证内部可比
- 限速 >= 10s/次（实测 gold-eval 的间隔就是 11-13s），不并发

用法：
    python3 collect_gold_urls.py --provider aliyun
    python3 collect_gold_urls.py --provider aliyun --limit 5    # 小样本试跑
"""

import argparse
import json
import os
import subprocess
import sys
import time
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
CLI = "/home/yuanwu/cspm/tools/cloud-ai-cli/cloud-ai-cli"


def gold_ids_used():
    """gold-eval 实际跑过的 40 道题（保证与既有数据同题）。"""
    ids = set()
    for prov in ("aliyun", "tencent", "huawei"):
        p = os.path.join(EXP, f"gold-eval-{prov}.jsonl")
        if os.path.exists(p):
            for line in open(p, encoding="utf-8"):
                ids.add(json.loads(line)["gold_id"])
    return ids


def load_gold():
    gold = {}
    for line in open(os.path.join(EXP, "gold-200.jsonl"), encoding="utf-8"):
        r = json.loads(line)
        gold[r.get("gold_id") or r["id"]] = r
    return gold


def ask(provider, question, timeout=180):
    cmd = [CLI, "ask", "--provider", provider, question, "--json"]
    t0 = time.time()
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        out = p.stdout.strip()
        # 兼容纯文本输出
        try:
            d = json.loads(out[out.find("{"):])
        except Exception:
            d = {"answer": out, "references": []}
        refs = []
        for x in d.get("references") or []:
            refs.append(x.get("url") if isinstance(x, dict) else x)
        return {"answer": d.get("answer") or "", "references": [u for u in refs if u],
                "latency_s": round(time.time() - t0, 1), "ok": True,
                "raw_keys": list(d.keys())}
    except Exception as e:
        return {"answer": "", "references": [], "latency_s": round(time.time() - t0, 1),
                "ok": False, "error": f"{type(e).__name__}: {str(e)[:120]}"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--provider", required=True, choices=["aliyun", "tencent", "huawei"])
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--delay", type=float, default=11.0)
    ap.add_argument("--own-only", action="store_true",
                    help="只跑该 provider 自家厂商的题（省 3/4 时间，α 只需 owner 引用）")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()

    gold = load_gold()
    ids = sorted(gold_ids_used(), key=lambda x: (len(x), x))
    if a.own_only:
        CN = {"aliyun": "阿里云", "tencent": "腾讯云", "huawei": "华为云"}
        ids = [i for i in ids if gold.get(i, {}).get("vendor") == CN[a.provider]]
        print(f"（own-only）筛选后 {len(ids)} 题")
    if a.limit:
        ids = ids[:a.limit]

    out = a.out or os.path.join(HERE, f"gold-urls-{a.provider}.jsonl")
    done = set()
    if os.path.exists(out):
        for line in open(out, encoding="utf-8"):
            try:
                r = json.loads(line)
                if r.get("ok"):
                    done.add(r["gold_id"])
            except Exception:
                pass
    print(f"{a.provider}: 目标 {len(ids)} 题，已完成 {len(done)}，输出 {out}")

    f = open(out, "a", encoding="utf-8")
    for n, gid in enumerate(ids, 1):
        if gid in done:
            continue
        g = gold.get(gid)
        if not g:
            continue
        r = ask(a.provider, g["question"])
        rec = {"gold_id": gid, "provider": a.provider, "question": g["question"],
               "gold_vendor": g["vendor"], "gold_answer": g["answer"],
               "asked_at": datetime.now().isoformat(timespec="seconds"),
               "n_refs": len(r["references"]), "references": r["references"],
               "answer": r["answer"], "latency_s": r["latency_s"], "ok": r["ok"]}
        if not r["ok"]:
            rec["error"] = r.get("error")
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        f.flush()
        print(f"  [{n}/{len(ids)}] {gid} refs={rec['n_refs']} {r['latency_s']}s "
              f"{(r['answer'] or '')[:40]}", flush=True)
        if n < len(ids):
            time.sleep(a.delay)
    f.close()
    print(f"\n完成 → {out}")


if __name__ == "__main__":
    sys.exit(main())
