# -*- coding: utf-8 -*-
"""批量把 120 道题发给对应厂商的官方 AI 助手，保存原始回答，供人工判档。"""
import json
import os
import subprocess
import sys
import time

CSV = "/home/yuanwu/cspm/.project/research/vecd/experiments/independent/out-120-3p/independent-annotate-C-steps.csv"
OUT = "/home/yuanwu/cspm/.agents/runs/d4338914-e72f-491c-9371-6ec58bf1af37/work/ai-answers"
CLI = "/home/yuanwu/cspm/tools/cloud-ai-cli/cloud-ai-cli"
HW_CONV = "662f73a10abe4e289ae12d04a7cd6e86"

os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, "/home/yuanwu/cspm/.project/research/vecd/experiments/independent/out-120-3p")


def load_rows():
    import csv
    return list(csv.DictReader(open(CSV, encoding="utf-8-sig")))


def run(provider, question, kw):
    path = os.path.join(OUT, f"{kw}.json")
    if os.path.exists(path):
        return "skip"
    cmd = [CLI, "ask", "--provider", provider, "--json", question]
    if provider == "tencent":
        cmd.insert(4, "--new")
    elif provider == "huawei":
        cmd.insert(4, "--session")
        cmd.insert(5, HW_CONV)
    t0 = time.time()
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=240)
        data = p.stdout.strip()
        try:
            obj = json.loads(data)
        except Exception:
            obj = {"answer": "", "references": [], "raw": data[:2000], "stderr": p.stderr[:800]}
        obj["_provider"] = provider
        obj["_question"] = question
        obj["_seconds"] = round(time.time() - t0, 1)
    except subprocess.TimeoutExpired:
        obj = {"answer": "", "references": [], "error": "timeout", "_provider": provider,
               "_question": question}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    return f"{obj.get('_seconds')}s len={len(obj.get('answer') or '')}"


def main():
    rows = load_rows()
    for r in rows:
        prov = r["厂商"]
        if prov == "腾讯云":
            p = "tencent"
        elif prov == "华为云":
            p = "huawei"
        else:
            continue  # 阿里云/AWS 单独处理
        kw = r["id"]
        res = run(p, r["题目"], kw)
        print(f"{kw} {prov} {res}", flush=True)


if __name__ == "__main__":
    main()
