#!/usr/bin/env python3
"""Cloud knowledge gold set lint（规范 §7.3 + quote 逐字子串校验）。

用法: python3 lint.py <annotated_dir> <pages_dir>
  annotated_dir 下放 *.jsonl，每条一条记录
  pages_dir 下放 <ID>.txt（fetch_many.py 抓到的官方正文）
输出: 逐条错误/警告 + 汇总；退出码 1 表示存在 ERROR
"""
import glob
import json
import os
import re
import sys

DOMAINS = {
    "help.aliyun.com": "阿里云",
    "cloud.tencent.com": "腾讯云",
    "support.huaweicloud.com": "华为云",
    "docs.aws.amazon.com": "AWS",
}
REQUIRED = [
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
CONFLICT = {"事实互斥", "条件不同", "产品映射错误", "版本不同", "粒度不同", "证据不足", "问题重解释", "无"}
ORIGIN = {"检查项", "盲答", "他云做法", "常识推断"}
DIFF = {"易", "中", "难"}
STAB = {"静态事实", "控制台路径", "可变默认值"}
STATUS = {"draft", "linted", "reviewed", "approved"}
BAN = ["取决于", "视情况", "一般情况下", "可能"]
PLACEHOLDER = ["以文档原文为准", "待补", "TBD", "占位"]


def norm(s: str) -> str:
    s = s.replace("\u3000", " ").replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u00a0", " ")
    return re.sub(r"\s+", "", s)


def load_pages(pages_dir: str) -> dict[str, str]:
    out = {}
    for p in glob.glob(os.path.join(pages_dir, "K-*.txt")):
        rid = os.path.basename(p)[:-4]
        out[rid] = norm(open(p, encoding="utf-8").read())
    for p in glob.glob(os.path.join(pages_dir, "*", "K-*.txt")):
        rid = os.path.basename(p)[:-4]
        out.setdefault(rid, norm(open(p, encoding="utf-8").read()))
    return out


def main() -> int:
    adir, pdir = sys.argv[1], sys.argv[2]
    pages = load_pages(pdir)
    recs = []
    for f in sorted(glob.glob(os.path.join(adir, "*.jsonl"))):
        for ln in open(f, encoding="utf-8"):
            if ln.strip():
                recs.append(json.loads(ln))
    errs: list[str] = []
    warns: list[str] = []
    ids = [r.get("id") for r in recs]
    expect = [f"K-{i:03d}" for i in range(1, 101)]
    if sorted(ids) != expect:
        miss = set(expect) - set(ids)
        extra = set(ids) - set(expect)
        dup = {i for i in ids if ids.count(i) > 1}
        errs.append(f"id 不连续/重复: 缺{sorted(miss)} 多{sorted(extra)} 重复{sorted(dup)}")
    for r in recs:
        rid = r.get("id", "?")
        for k in REQUIRED:
            v = r.get(k)
            if v is None or str(v).strip() == "":
                errs.append(f"{rid}: 字段 {k} 为空（缺失须写「无」）")
        if r.get("vendor") not in {"阿里云", "腾讯云", "华为云", "AWS"}:
            errs.append(f"{rid}: vendor 非法 {r.get('vendor')}")
        q = str(r.get("question", ""))
        a = str(r.get("answer", ""))
        if not q.endswith("？"):
            errs.append(f"{rid}: question 未以「？」结尾")
        if a and norm(a) and norm(a) in norm(q):
            errs.append(f"{rid}: question 泄漏了完整 answer")
        for b in BAN:
            if b in a:
                errs.append(f"{rid}: answer 含禁词 {b}")
        qt = str(r.get("evidence_quote", ""))
        n = len(qt)
        if n < 10 or n > 300:
            errs.append(f"{rid}: evidence_quote 长度 {n} 不在 10-300")
        for p in PLACEHOLDER:
            if p in qt:
                errs.append(f"{rid}: evidence_quote 含占位符 {p}")
        url = str(r.get("evidence_url", ""))
        host = url.split("/")[2] if "//" in url else ""
        if host not in DOMAINS:
            errs.append(f"{rid}: evidence_url 域名非法 {host}")
        elif DOMAINS[host] != r.get("vendor"):
            errs.append(f"{rid}: evidence_url 域名与 vendor 不匹配 {host} vs {r.get('vendor')}")
        if r.get("conflict_type") not in CONFLICT:
            errs.append(f"{rid}: conflict_type 非法 {r.get('conflict_type')}")
        if r.get("wrong_answer_origin") not in ORIGIN:
            errs.append(f"{rid}: wrong_answer_origin 非法 {r.get('wrong_answer_origin')}")
        if r.get("difficulty") not in DIFF:
            errs.append(f"{rid}: difficulty 非法 {r.get('difficulty')}")
        if r.get("fact_stability") not in STAB:
            errs.append(f"{rid}: fact_stability 非法 {r.get('fact_stability')}")
        if r.get("review_status") not in STATUS:
            errs.append(f"{rid}: review_status 非法 {r.get('review_status')}")
        for k, v in r.items():
            if isinstance(v, str) and ("\n" in v or "\r" in v):
                errs.append(f"{rid}: 字段 {k} 含换行符")
        # quote 逐字校验
        page = pages.get(rid)
        if page is None:
            warns.append(f"{rid}: 缺少抓取正文，无法校验 quote")
        elif norm(qt) and norm(qt) not in page:
            errs.append(f"{rid}: evidence_quote 未出现在 {url} 的抓取正文中（疑似编造或被改写）")
    # 事实级去重
    seen = {}
    for r in recs:
        key = (r.get("vendor"), r.get("product"), norm(str(r.get("answer", ""))))
        if key in seen:
            errs.append(f"{r.get('id')}: 与 {seen[key]} 事实级重复（vendor+product+answer 相同）")
        else:
            seen[key] = r.get("id")
    print(f"记录数 {len(recs)}")
    for e in errs:
        print("ERROR", e)
    for w in warns:
        print("WARN ", w)
    print(f"\nERROR {len(errs)} / WARN {len(warns)}")
    return 1 if errs else 0


if __name__ == "__main__":
    raise SystemExit(main())
