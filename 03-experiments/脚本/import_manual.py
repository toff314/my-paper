"""把人工采集的 CSV 转成统一 jsonl，供后续分析直接使用。

输入：manual-collection/sheet-<provider>.csv（人工在网页里采集、粘贴回答）
输出：teacher-manual-<provider>.jsonl（字段与 teacher-v2-*.jsonl 对齐）

为什么单独写一个：人工采集的字段名带中文括号，且 refs 是分号分隔的字符串，
需要解析成 references 列表，才能复用已有的 analyze / ega / analyze_gold 等脚本。

用法：
    python3 import_manual.py --provider tencent
    python3 import_manual.py --all
"""

import argparse
import csv
import io
import json
import os
import re
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(HERE, "manual-collection")

# CSV 表头里带中文说明，按前缀匹配更稳
COL = {
    "qid": "qid", "type": "type", "question": "question",
    "answer": "answer", "refs": "refs", "asked_at": "asked_at",
    "collector": "collector", "notes": "notes",
}


def pick(row: dict, key: str) -> str:
    """按列名前缀取值（表头形如 'answer（粘贴完整回答）'）。"""
    for k, v in row.items():
        if k and k.strip().startswith(COL[key]):
            return (v or "").strip()
    return ""


def parse_refs(text: str) -> list[dict]:
    """把 ';' 或换行分隔的 URL 串解析成 references 列表。"""
    urls = [u.strip() for u in re.split(r"[;\n]+", text or "") if u.strip().startswith("http")]
    return [{"index": i, "title": "", "url": u} for i, u in enumerate(urls, 1)]


def convert(provider: str) -> int:
    src = os.path.join(SRC_DIR, f"sheet-{provider}.csv")
    if not os.path.exists(src):
        print(f"缺少 {src}", file=sys.stderr)
        return 2
    raw = open(src, "rb").read().decode("utf-8-sig")
    rows = list(csv.DictReader(io.StringIO(raw)))

    out_path = os.path.join(HERE, f"teacher-manual-{provider}.jsonl")
    kept = empty = 0
    with open(out_path, "w", encoding="utf-8") as f:
        for r in rows:
            qid = pick(r, "qid")
            if not qid:
                continue
            ans = pick(r, "answer")
            refs = parse_refs(pick(r, "refs"))
            rec = {
                "question_id": qid,
                "type": pick(r, "type"),
                "provider": provider,
                "question": pick(r, "question"),
                "answer": ans,
                "references": refs,
                "latency_s": None,          # 人工采集无机器延迟
                "ok": bool(ans),
                "error": "" if ans else (pick(r, "notes") or "空回答"),
                "source": "manual-web",
                "asked_at": pick(r, "asked_at") or datetime.now().isoformat(timespec="seconds"),
                "collector": pick(r, "collector"),
                "notes": pick(r, "notes"),
            }
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            kept += 1
            empty += 0 if ans else 1
    print(f"[{provider}] {kept} 条（其中空回答 {empty} 条）→ {out_path}")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--provider", choices=["aliyun", "tencent", "huawei"])
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args(argv)
    providers = ["aliyun", "tencent", "huawei"] if args.all else [args.provider]
    for p in providers:
        if p:
            convert(p)
    return 0


if __name__ == "__main__":
    sys.exit(main())
