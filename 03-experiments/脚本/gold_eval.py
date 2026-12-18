"""在人工 gold set 上测教师真实正确率（不是代理指标）。

判定逻辑（可自动化，需抽样复核）：
    每条 gold 有：answer（含具体值）、common_wrong_answer（常见错误答案）
    1. 从 answer 抽"关键值"：数字、英文标识符、长度≥2 的中文专有词
    2. 从 common_wrong_answer 抽"错误值"
    3. 教师回答里命中关键值 → 加 1；命中错误值 → 减 1
    4. 正分且无错误命中 = 正确；命中错误值 = 答错；两者都无 = 无法判定

三档结果比二值更诚实：教师可能"没答这个点"，那不等于答错。

用法：
    python3 gold_eval.py --provider tencent --sample 40
"""

import argparse
import json
import os
import random
import re
import sys
import time
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import quota  # noqa: E402
import selflearn as sl  # noqa: E402

GOLD = os.path.join(HERE, "gold-200.jsonl")
PER_VENDOR = 10          # 四家各 10 条 = 40 题
random.seed(20261030)

NUM = re.compile(r"\d+(?:\.\d+)?(?:\s*(?:KB|MB|GB|TB|个|天|秒|分钟|次|小时))?", re.I)
EN = re.compile(r"\b[A-Za-z][A-Za-z0-9_.\-]{2,30}\b")
# 中文结论词：这些词承载"是/否/默认/唯一"这类判定方向
CN_CONCLUSION = re.compile(r"(不能|不可以|不会|不支持|不允许|无需|必须|只有|仅|默认(?:是|为|打开|关闭|拒绝|允许|私有)|"
                           r"私有读写|公开|拒绝|允许|开启|关闭|启用|禁用)")
STOP = {"the", "and", "for", "with", "that", "this", "cloud", "aws", "is", "of", "to",
        "api", "json", "sdk", "xml", "http", "https"}


def key_values(text: str) -> dict:
    """抽关键值，分三类：数值（带单位）、英文标识、中文结论词。"""
    t = text or ""
    return {
        "num": {m.group(0).replace(" ", "") for m in NUM.finditer(t)},
        "en": {w for w in EN.findall(t) if w.lower() not in STOP and len(w) >= 3},
        "cn": set(CN_CONCLUSION.findall(t)),
    }


def hit(values: dict, answer: str) -> dict:
    """命中判定：数值用边界匹配（防 10 命中 100），英文用词边界，中文用子串。"""
    a = answer or ""
    num_hit = []
    for v in values["num"]:
        # 严格边界：v 前后不能紧跟数字
        if re.search(rf"(?<![\d.]){re.escape(v)}(?![\d.])", a):
            num_hit.append(v)
    en_hit = [v for v in values["en"] if re.search(rf"\b{re.escape(v)}\b", a)]
    cn_hit = [v for v in values["cn"] if v in a]
    return {"num": num_hit, "en": en_hit, "cn": cn_hit,
            "total": len(num_hit) + len(en_hit) + len(cn_hit)}


def sample() -> list[dict]:
    rows = [json.loads(l) for l in open(GOLD, encoding="utf-8") if l.strip()]
    by_v = {}
    for r in rows:
        by_v.setdefault(r["vendor"], []).append(r)
    picked = []
    for v, pool in by_v.items():
        # 先在安全域内分层，再补足
        by_dom = {}
        for r in pool:
            by_dom.setdefault(r["security_domain"], []).append(r)
        chosen = []
        for dom, items in by_dom.items():
            random.shuffle(items)
            chosen.append(items[0])
        rest = [r for r in pool if r not in chosen]
        random.shuffle(rest)
        chosen += rest[: max(0, PER_VENDOR - len(chosen))]
        picked += chosen[:PER_VENDOR]
    return picked


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--provider", required=True, choices=["aliyun", "tencent", "huawei"])
    ap.add_argument("--sample", type=int, default=0, help="0=用固定 40 题抽样")
    ap.add_argument("--timeout", type=int, default=180)
    ap.add_argument("--interleave", action="store_true",
                    help="按自家/他云交替排序（避免配额耗尽造成'先好后全空'的混淆）")
    ap.add_argument("--max", type=int, default=0, help="本次最多跑几条")
    args = ap.parse_args(argv)

    subset = sample()
    if args.sample:
        subset = subset[: args.sample]
    if args.interleave:
        VM = {"aliyun": "阿里云", "tencent": "腾讯云", "huawei": "华为云"}
        own = [r for r in subset if r["vendor"] == VM.get(args.provider)]
        oth = [r for r in subset if r["vendor"] != VM.get(args.provider)]
        mixed = []
        for i in range(max(len(own), len(oth))):
            if i < len(own):
                mixed.append(own[i])
            if i < len(oth):
                mixed.append(oth[i])
        subset = mixed
        print(f"[{args.provider}] 交替排序：自家 {len(own)} + 他云 {len(oth)}", flush=True)
    if args.max:
        subset = subset[: args.max]
    out_path = os.path.join(HERE, f"gold-eval-{args.provider}.jsonl")
    done = set()
    if os.path.exists(out_path):
        for line in open(out_path, encoding="utf-8"):
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            # 不能只看 ok：空答案的记录 ok=False，但已经采过了，不能重跑。
            # 之前用 ok 判断，导致 10 条空答案题被反复重采，白耗配额。
            if r.get("gold_id"):
                done.add(r["gold_id"])

    budget = quota.remain(args.provider)
    if budget <= 0:
        print(f"[{args.provider}] 今日配额已用尽（上限 {quota.DAILY_CAP.get(args.provider)}），明天再跑", flush=True)
        return 0
    if len(subset) - len(done) > budget:
        print(f"[{args.provider}] 本次只跑 {budget} 条（今日剩余配额），其余留到明天", flush=True)
        subset = [r for r in subset if r["gold_id"] not in done][:budget]
    print(f"[{args.provider}] 抽样 {len(subset)} 题，已完成 {len(done)} 题", flush=True)
    for idx, g in enumerate(subset, 1):
        gid = g["gold_id"]
        if gid in done:
            continue
        q = g["question"]
        res = sl.ask(args.provider, q, timeout=args.timeout)
        quota.record(args.provider, note=f"gold_eval:{gid}")
        ans = res.get("answer") or ""
        kv, wv = key_values(g["answer"]), key_values(g["common_wrong_answer"])
        hk, hw = hit(kv, ans), hit(wv, ans)
        # 错误值若同时也是关键值或关键值的子串，不算命中错误（如 10 vs 100）
        def pure(vals, kind):
            return [v for v in vals
                    if v not in kv[kind]
                    and not any(v in k and v != k for k in kv[kind])]
        hw["num"] = pure(hw["num"], "num")
        hw["en"] = pure(hw["en"], "en")
        hit_key = hk["num"] + hk["en"] + hk["cn"]
        hit_wrong = hw["num"] + hw["en"]
        if not ans.strip():
            verdict = "空答案"
        elif hit_wrong:
            verdict = "答错"
        elif hk["num"] or hk["en"] or len(hk["cn"]) >= 1:
            verdict = "正确"
        else:
            verdict = "未覆盖"
        rec = {
            "gold_id": gid, "gold_vendor": g["vendor"], "product": g["product"],
            "security_domain": g["security_domain"], "difficulty": g["difficulty"],
            "conflict_type": g["conflict_type"], "fact_stability": g["fact_stability"],
            "question": q, "gold_answer": g["answer"], "common_wrong_answer": g["common_wrong_answer"],
            "provider": args.provider, "asked_at": datetime.now().isoformat(timespec="seconds"),
            "answer": ans, "refs": len(res.get("references") or []),
            "latency_s": res.get("latency_s"), "ok": res.get("ok"),
            "hit_key": hit_key[:6], "hit_wrong": hit_wrong[:6],
            "verdict": verdict, "same_vendor": g["vendor"] == args.provider,
        }
        with open(out_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print(f"[{args.provider}] {idx}/{len(subset)} {gid} {g['vendor']}/{g['product'][:12]} "
              f"→ {verdict} (key={len(hit_key)} wrong={len(hit_wrong)}) {rec['latency_s']}s",
              flush=True)
        time.sleep(0.5)
    return 0


if __name__ == "__main__":
    sys.exit(main())
