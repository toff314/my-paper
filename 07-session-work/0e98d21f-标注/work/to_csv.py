#!/usr/bin/env python3
"""把 annotated/*.jsonl 汇总为交付 CSV（UTF-8 with BOM，20 列，字段内无换行）。

用法: python3 to_csv.py <annotated_dir> <out_csv>
"""
import csv
import glob
import json
import os
import sys

COLS = [
    "id",
    "vendor",
    "product",
    "security_domain",
    "question",
    "answer",
    "conditions",
    "evidence_url",
    "evidence_quote",
    "common_wrong_answer",
    "conflict_type",
    "evidence_accessed_at",
    "wrong_answer_origin",
    "difficulty",
    "fact_stability",
    "annotator",
    "reviewer",
    "review_status",
    "pilot_error_rate",
    "conflict_with",
]


def main() -> int:
    adir, out = sys.argv[1], sys.argv[2]
    recs = []
    for f in sorted(glob.glob(os.path.join(adir, "*.jsonl"))):
        for ln in open(f, encoding="utf-8"):
            if ln.strip():
                recs.append(json.loads(ln))
    recs.sort(key=lambda r: r.get("id", ""))
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
        w.writeheader()
        for r in recs:
            row = {}
            for c in COLS:
                v = r.get(c, "无")
                v = "" if v is None else str(v)
                v = v.replace("\r", " ").replace("\n", " ").strip()
                row[c] = v if v else "无"
            w.writerow(row)
    print(f"wrote {len(recs)} rows -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
