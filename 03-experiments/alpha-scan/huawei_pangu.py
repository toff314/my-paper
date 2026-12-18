#!/usr/bin/env python3
"""华为盘古 Doer 采集器（走 conversations/{id}/send-message，SSE 流）。

为什么单独写
------------
cloud-ai-cli 的华为实现走的是旧端点，且缺 `portal-csrf` header；
这个端点经实测可用，只需 cookie + 5 个 header，**不需要 vk 签名**。

用法：
    python3 huawei_pangu.py --question "华为云 OBS 支持哪几种存储类别"
    python3 huawei_pangu.py --gold   # 批量采 gold 题（供 α 扫描用）
"""

import argparse
import json
import os
import re
import sys
import time
import socket

import requests  # 用 stream=True 逐行读 SSE（urllib 的 read 会阻塞）
from datetime import datetime

# portal.huaweicloud.com 只解析出 AAAA（IPv6），走 IPv6 会挂死——强制 A 记录
import urllib3.util.connection as _uc
_uc.allowed_gai_family = lambda: socket.AF_INET

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)

BASE = "https://portal.huaweicloud.com/rest/apigw/cdi/rest/cdi/pangudoercoreservice/v1"

# 从浏览器 Copy as cURL 得到的会话 ID；若失效可换成任意有效会话
CONV_ID = os.environ.get("HW_CONV_ID", "1d4145f21b9c4d6bbe45e89e68279c16")

COOKIE = os.environ.get("HW_COOKIE", "")

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36")

WISE = ("3.d3d3Lmh1YXdlaWNsb3VkLmNvbS98L2h0bWwvYm9keS9kaXZbNl0vZGl2WzRdL2Rpdi9kaXZbMV0vaXw="
        ".f7dccb849eff41ca87bd91f20abf23c0..1793759713044")


def _cookie_dict():
    d = {}
    for part in COOKIE.split(";"):
        part = part.strip()
        if "=" in part:
            k, v = part.split("=", 1)
            d[k] = v
    return d


def ask(question, timeout=60):
    ck = _cookie_dict()
    body = {
        "context_info": {
            "device": {"user_agent": UA, "type": "pc"},
            "page": {"url": "https://www.huaweicloud.com/", "title": "华为云"},
            "user": {"domain_id": ck.get("domain_tag", "")},
            "service": {"regionId": "", "projectId": ""},
            "referrer": {"hidden_question": False},
            "addition": {}, "invoke_from": {},
        },
        "result_info": {}, "version_id": "V2",
        "question": question,
        "suggestion": {"from": "NA", "id": ""},
        "replay_flag": 0, "file_ids": [], "skill_info": None, "question_id": "",
    }
    headers = {
        "accept": "*/*", "accept-language": "zh-cn",
        "content-type": "application/json",
        "origin": "https://www.huaweicloud.com",
        "referer": "https://www.huaweicloud.com/",
        "user-agent": UA,
        "wise-groupid": WISE,
        "x-aiassist-uuid": ck.get("vk", ""),
        "x-pangu-version": "20261101",
        "portal-csrf": ck.get("portal_csrf", ""),
        "Cookie": COOKIE,
    }
    url = f"{BASE}/conversations/{CONV_ID}/send-message"

    t0 = time.time()
    parts, refs = [], set()
    try:
        resp = requests.post(url, json=body, headers=headers,
                             timeout=(10, timeout), stream=True)
        if resp.status_code != 200:
            return {"ok": False, "error": f"HTTP {resp.status_code}: {resp.text[:120]}",
                    "answer": "", "references": [], "latency_s": round(time.time() - t0, 1)}
        for line in resp.iter_lines(decode_unicode=True):
            if not line or not line.startswith("data:"):
                continue
            try:
                e = json.loads(line[5:])
            except Exception:
                continue
            if e.get("content"):
                parts.append(e["content"])
            for m in re.finditer(r"https?://[^\s\)\]\"\\]+", json.dumps(e, ensure_ascii=False)):
                u = m.group(0).rstrip("\u3002\uff09)")
                if "huaweicloud.com" in u:
                    refs.add(u)
            if e.get("event") in ("done", "finish"):
                break
        resp.close()
    except Exception as ex:
        return {"ok": False, "error": f"{type(ex).__name__}: {str(ex)[:120]}",
                "answer": "".join(parts), "references": sorted(refs),
                "latency_s": round(time.time() - t0, 1)}
    return {"ok": True, "answer": "".join(parts), "references": sorted(refs),
            "latency_s": round(time.time() - t0, 1)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--question")
    ap.add_argument("--gold", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--delay", type=float, default=6.0)
    a = ap.parse_args()

    if not COOKIE:
        print("请先 export HW_COOKIE='<浏览器复制的完整 cookie>'")
        return 1

    if a.question:
        r = ask(a.question)
        print(f"ok={r['ok']} {r['latency_s']}s | 引用 {len(r['references'])} 条")
        print(r["answer"][:600] if r["ok"] else r.get("error"))
        return 0

    # 批量采 gold 题（自家厂商 = 华为云）
    gold = {}
    for line in open(os.path.join(EXP, "gold-200.jsonl"), encoding="utf-8"):
        d = json.loads(line)
        gold[d.get("gold_id") or d["id"]] = d
    ids = set()
    for p in ("aliyun", "tencent", "huawei"):
        fp = os.path.join(EXP, f"gold-eval-{p}.jsonl")
        if os.path.exists(fp):
            ids |= {json.loads(l)["gold_id"] for l in open(fp, encoding="utf-8")}
    todo = [i for i in sorted(ids) if gold.get(i, {}).get("vendor") == "华为云"]
    if a.limit:
        todo = todo[:a.limit]

    out = os.path.join(HERE, "gold-urls-huawei.jsonl")
    done = set()
    if os.path.exists(out):
        for line in open(out, encoding="utf-8"):
            try:
                r = json.loads(line)
                if r.get("ok") and r.get("answer"):
                    done.add(r["gold_id"])
            except Exception:
                pass
    print(f"华为 gold 题 {len(todo)} 道，已完成 {len(done)}")
    f = open(out, "a", encoding="utf-8")
    for n, gid in enumerate(todo, 1):
        if gid in done:
            continue
        g = gold[gid]
        r = ask(g["question"])
        rec = {"gold_id": gid, "provider": "huawei", "question": g["question"],
               "gold_vendor": g["vendor"], "gold_answer": g["answer"],
               "asked_at": datetime.now().isoformat(timespec="seconds"),
               "n_refs": len(r["references"]), "references": r["references"],
               "answer": r["answer"], "latency_s": r["latency_s"], "ok": r["ok"]}
        if not r["ok"]:
            rec["error"] = r.get("error")
        f.write(json.dumps(rec, ensure_ascii=False) + "\n"); f.flush()
        print(f"  [{n}/{len(todo)}] {gid} refs={rec['n_refs']} {r['latency_s']}s "
              f"{(r['answer'] or '')[:36]}", flush=True)
        if n < len(todo):
            time.sleep(a.delay)
    f.close()
    print(f"→ {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
