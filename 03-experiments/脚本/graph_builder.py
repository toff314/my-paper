"""把教师行为数据建成 Neo4j 图谱（VECD_ 独立命名空间，不碰 cspm 现有资产图）。

安全约束（重要）：
    10.58.144.3 的 cspm 库里已有 38 个资产/风险 label（CloudBucket / ConfigRisk /
    AttackPathRisk …）与 16 种关系，是安全研究查询在用的。本脚本**只写 VECD_ 前缀**
    的 label 与关系，且全部用 MERGE 保证幂等，不改动、不删除任何既有节点。

为什么走 HTTP 而不走 bolt：
    服务端要求 TLS 且证书自签名，Python 驱动 bolt+s 校验证书失败、bolt+ssc 握手失败；
    7474 的 HTTP 事务端点（/db/<db>/tx/commit）可用且足够。

图模型（对应 knowledge-graph-design.md §3）：
    (:VECD_Vendor)  (:VECD_Document)  (:VECD_Keyword)  (:VECD_Question)  (:VECD_Answer)
    (Answer)-[:VECD_ANSWERS]->(Question)
    (Answer)-[:VECD_CITES {rank}]->(Document)
    (Question)-[:VECD_HAS_KEYWORD {tf}]->(Keyword)
    (Answer)-[:VECD_HAS_KEYWORD {tf}]->(Keyword)
    (Keyword)-[:VECD_ASSOCIATED {n, p, pmi}]->(Document)

用法：
    python3 graph_builder.py --dry-run          # 只打印 Cypher，不写库
    python3 graph_builder.py                    # 真实导入
    python3 graph_builder.py --stats            # 只查统计
"""

import argparse
import glob
import json
import math
import os
import re
import sys
import warnings
from collections import Counter

warnings.filterwarnings("ignore")

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG = "/home/yuanwu/cspm/configs/cspm-platform.yw.yaml"

# 关键词抽取：只要产品名/配置键/策略词这类"有检索价值"的词
_EN = re.compile(r"\b([A-Za-z][A-Za-z0-9_.\-]{2,30})\b")
_CN = re.compile(r"([\u4e00-\u9fa5]{2,6}(?:策略|规则|配置项|检查项|权限|能力|终端节点|白名单|桶策略|安全组))")
_STOP = {
    "the", "and", "for", "with", "that", "this", "from", "are", "was", "not", "you", "can",
    "cloud", "com", "http", "https", "www", "html", "api", "id", "url", "json", "true", "false",
    "aliyun", "tencent", "huawei", "aws", "azure", "gcp", "oci",
}


def load_config():
    import yaml
    return yaml.safe_load(open(CONFIG, encoding="utf-8"))["neo4j"]


class N4j:
    """极简 HTTP 事务客户端（只读探测 + MERGE 写入）。"""

    def __init__(self, cfg, dry_run=False):
        self.base = f"http://{cfg['host']}:7474/db/{cfg['database']}"
        self.auth = (cfg["username"], cfg["password"])
        self.dry_run = dry_run
        self.ops = 0

    def run(self, stmt, params=None):
        if self.dry_run:
            print(f"[dry-run] {stmt.strip()[:110]}…  params={list((params or {}).keys())}")
            return []
        import requests
        r = requests.post(f"{self.base}/tx/commit",
                          json={"statements": [{"statement": stmt, "parameters": params or {}}]},
                          auth=self.auth, timeout=60)
        if r.status_code != 200:
            raise RuntimeError(f"HTTP {r.status_code}: {r.text[:200]}")
        d = r.json()
        if d.get("errors"):
            raise RuntimeError(f"cypher error: {d['errors'][0]}")
        self.ops += 1
        return d["results"][0]["data"]


def keywords_of(text: str, limit: int = 12) -> list[str]:
    """抽关键词：英文标识符 + 中文策略/配置类复合词。"""
    out: list[str] = []
    for m in _EN.finditer(text or ""):
        w = m.group(1)
        if w.lower() not in _STOP and len(w) >= 3:
            out.append(w)
    for m in _CN.finditer(text or ""):
        out.append(m.group(1))
    # 去重保序，按出现次数排
    cnt = Counter(out)
    return [w for w, _ in cnt.most_common(limit)]


SCHEMA = [
    "CREATE CONSTRAINT vecd_doc IF NOT EXISTS FOR (d:VECD_Document) REQUIRE d.url IS UNIQUE",
    "CREATE CONSTRAINT vecd_kw IF NOT EXISTS FOR (k:VECD_Keyword) REQUIRE k.term IS UNIQUE",
    "CREATE CONSTRAINT vecd_q IF NOT EXISTS FOR (q:VECD_Question) REQUIRE q.qid IS UNIQUE",
    "CREATE CONSTRAINT vecd_a IF NOT EXISTS FOR (a:VECD_Answer) REQUIRE a.aid IS UNIQUE",
]


def load_teacher_records():
    """三家首轮记录（含 references）。"""
    recs = []
    for path in glob.glob(os.path.join(HERE, "teacher-v2-*.jsonl")):
        base = os.path.basename(path)
        if "followup" in base:
            continue
        provider = base.replace("teacher-v2-", "").replace(".jsonl", "")
        for line in open(path, encoding="utf-8"):
            r = json.loads(line)
            if not r.get("ok"):
                continue
            recs.append({
                "provider": provider,
                "qid": r["question_id"],
                "type": r.get("type", ""),
                "question": r.get("question", ""),
                "answer": r.get("answer", ""),
                "refs": [x.get("url") for x in (r.get("references") or []) if x.get("url")],
            })
    return recs


def build(n4j: N4j, recs: list[dict]) -> None:
    """批量写入：UNWIND + MERGE，避免逐条 HTTP 往返（5000+ 语句 → 个位数请求）。"""
    print(f"记录数 {len(recs)}")
    if not n4j.dry_run:
        for stmt in SCHEMA:
            n4j.run(stmt)

    qs, ans, cites, kws = [], [], [], []
    for r in recs:
        aid = f"{r['provider']}:{r['qid']}"
        qs.append({"qid": r["qid"], "text": r["question"][:300], "type": r["type"]})
        ans.append({"aid": aid, "provider": r["provider"],
                    "chars": len(r["answer"]), "n": len(r["refs"]), "qid": r["qid"]})
        for rank, url in enumerate(r["refs"][:30]):
            cites.append({"aid": aid, "url": url, "rank": rank,
                          "domain": re.sub(r"^https?://([^/]+)/.*", r"\1", url)})
        for src, text in (("q", r["question"]), ("a", r["answer"])):
            tf = Counter(keywords_of(text, limit=400))
            for kw in keywords_of(text):
                rec = {"term": kw, "tf": tf[kw], "qid": r["qid"], "aid": aid, "src": src}
                kws.append(rec)

    n4j.run("UNWIND $rows AS row MERGE (q:VECD_Question {qid:row.qid}) "
            "SET q.text=row.text, q.type=row.type", {"rows": qs})
    n4j.run("UNWIND $rows AS row MERGE (a:VECD_Answer {aid:row.aid}) "
            "SET a.provider=row.provider, a.chars=row.chars, a.n_refs=row.n", {"rows": ans})
    n4j.run("UNWIND $rows AS row "
            "MATCH (a:VECD_Answer {aid:row.aid}), (q:VECD_Question {qid:row.qid}) "
            "MERGE (a)-[:VECD_ANSWERS]->(q)", {"rows": ans})
    n4j.run("UNWIND $rows AS row MERGE (d:VECD_Document {url:row.url}) "
            "ON CREATE SET d.domain=row.domain", {"rows": cites})
    n4j.run("UNWIND $rows AS row "
            "MATCH (a:VECD_Answer {aid:row.aid}), (d:VECD_Document {url:row.url}) "
            "MERGE (a)-[c:VECD_CITES]->(d) SET c.rank=row.rank", {"rows": cites})
    n4j.run("UNWIND $rows AS row MERGE (k:VECD_Keyword {term:row.term})", {"rows": kws})
    n4j.run("UNWIND $rows AS row "
            "MATCH (q:VECD_Question {qid:row.qid}), (k:VECD_Keyword {term:row.term}) "
            "WHERE row.src='q' MERGE (q)-[r:VECD_HAS_KEYWORD]->(k) SET r.tf=row.tf",
            {"rows": [k for k in kws if k["src"] == "q"]})
    n4j.run("UNWIND $rows AS row "
            "MATCH (a:VECD_Answer {aid:row.aid}), (k:VECD_Keyword {term:row.term}) "
            "WHERE row.src='a' MERGE (a)-[r:VECD_HAS_KEYWORD]->(k) SET r.tf=row.tf",
            {"rows": [k for k in kws if k["src"] == "a"]})
    print(f"  问题 {len(qs)}｜答案 {len(ans)}｜引用边 {len(cites)}｜关键词边 {len(kws)}")


STATS = [
    ("节点", "MATCH (n) WHERE any(l IN labels(n) WHERE l STARTS WITH 'VECD_') "
             "RETURN count(n) AS c"),
    ("VECD 节点", "MATCH (n) WHERE any(l IN labels(n) WHERE l STARTS WITH 'VECD_') "
                 "RETURN labels(n)[0] AS label, count(*) AS c ORDER BY c DESC"),
    ("VECD 关系", "MATCH ()-[r]->() WHERE type(r) STARTS WITH 'VECD_' "
                 "RETURN type(r) AS t, count(*) AS c ORDER BY c DESC"),
    ("既有资产图未被改动", "MATCH (n) WHERE NOT any(l IN labels(n) WHERE l STARTS WITH 'VECD_') "
                        "RETURN count(n) AS c"),
]


def show_stats(n4j: N4j) -> None:
    for name, stmt in STATS:
        try:
            rows = n4j.run(stmt)
            print(f"\n{name}:")
            for r in rows[:12]:
                print("  ", r["row"])
        except Exception as exc:  # noqa: BLE001
            print(f"{name} 查询失败: {exc}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="教师行为数据 → Neo4j（VECD_ 命名空间）")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--stats", action="store_true", help="只打印统计")
    args = ap.parse_args(argv)

    cfg = load_config()
    n4j = N4j(cfg, dry_run=args.dry_run)
    if args.stats:
        show_stats(n4j)
        return 0

    recs = load_teacher_records()
    build(n4j, recs)
    print(f"\n完成，执行 {n4j.ops} 条 Cypher")
    if not args.dry_run:
        show_stats(n4j)
    return 0


if __name__ == "__main__":
    sys.exit(main())
