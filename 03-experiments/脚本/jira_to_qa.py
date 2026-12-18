"""Jira Bug → 知识问答标注提取器。

思路（对应「用 Jira 转 gold 标注」）：
    CSPMPROD 的 Bug 评论几乎是标准格式：**根因 / 修复 / 验证**。
    一条 Bug 就是一条「问题—答案—证据」三元组：
        问题  = summary 改写而成（"XX 检查项的正确判定逻辑是什么？"）
        答案  = 评论里的根因 + 修复要点
        证据  = commit hash / 修改文件 / 验证方式（可执行验证，对应 E3）

数据来源两种：
    1. --rest：用 JIRA_TOKEN 直接调 REST API 批量拉（推荐，可拉上千条）
    2. --from-json：从已导出的 issue json 数组提取（离线可用）

用法：
    export JIRA_TOKEN=<personal-access-token>
    python3 jira_to_qa.py --rest --jql 'project = CSPMPROD AND issuetype = Bug AND summary ~ "检查"' --limit 200
    python3 jira_to_qa.py --selftest          # 用内置样例验证提取逻辑，零网络
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
JIRA_BASE = "https://jira.qianxin-inc.cn"

# summary 里的固定标签：【分类】厂商"检查项名"问题描述。
_TAG_RE = re.compile(r"^【[^】]+】\s*")
_QUOTED_RE = re.compile(r"[“\"]([^”\"]{4,60})[”\"]")
_VENDORS = ("阿里云", "腾讯云", "华为云", "AWS", "Azure", "GCP", "OCI", "天翼云", "百度云")

# 问题描述 → 问句模板
_TEMPLATES = [
    (r"实现有误|实现错误|生效有误|命中有误", "{vendor}「{item}」的正确判定逻辑（命中条件）是什么？"),
    (r"修复建议|修复方案|修复步骤", "{vendor}「{item}」的正确修复步骤是什么？每一步在控制台的入口在哪？"),
    (r"描述信息?|描述需优化|描述错误|英文名", "{vendor}「{item}」的准确定义与适用范围是什么？"),
    (r"检查结果|检查有问题|检查项", "{vendor}「{item}」在什么条件下应命中、什么条件下不应命中？"),
    (r"未显示|未完全显示|显示重复|显示错误|没有展示", "{vendor} 的 {item} 应包含哪些字段？各字段的语义是什么？"),
]
_DEFAULT_TEMPLATE = "{vendor}「{item}」的准确行为是什么？"

# 评论里的答案章节
# 章节标题后面**可能没有冒号**（实测 "**根因**\n规则读..." 很常见），
# 因此冒号可选，且允许标题独占一行。
_SECTION_PATTERNS = {
    "root_cause": r"(?:\*\*)?(?:根因|出错原因|问题定位)(?:\*\*)?[：:]?[ \t]*\n?\s*(.+?)(?=\n(?:\*\*)?(?:修复|解决方案|验证|复验|解决|修改文件|提交)|\Z)",
    "fix": r"(?:\*\*)?(?:修复|解决方案|解决思路|修改)(?:\*\*)?[：:]?[ \t]*\n?\s*(.+?)(?=\n(?:\*\*)?(?:验证|复验|修改文件|提交)|\Z)",
    "verify": r"(?:\*\*)?(?:验证|复验)(?:\*\*)?[：:]?[ \t]*\n?\s*(.+?)(?=\n(?:\*\*)?(?:修改文件|提交)|\Z)",
}
_COMMIT_RE = re.compile(r"\b([0-9a-f]{7,40})\b")
_FILE_RE = re.compile(r"((?:configs|platform|internal)/[A-Za-z0-9_./-]+\.(?:yaml|yml|go|rego|json|proto))")


def detect_vendor(text: str) -> str:
    for v in _VENDORS:
        if v in text:
            return v
    return ""


def to_question(summary: str) -> dict:
    """summary → {question, vendor, item, kind}。"""
    raw = _TAG_RE.sub("", summary or "").strip()
    vendor = detect_vendor(raw)
    # 优先取「检查项」后面的完整短语：嵌套引号场景（确保为"root"帐户启用MFA）下
    # 按引号取会只得到 "root"，按"检查项 … 有问题"取才完整。
    item = ""
    m_check = re.search(r"检查项[：:]?\s*(.+?)(?:有问题|实现有误|有误|描述|修复建议|$)", raw)
    if m_check and len(m_check.group(1).strip()) >= 6:
        item = m_check.group(1).strip()
    if not item:
        candidates = [m.group(1).strip() for m in _QUOTED_RE.finditer(raw)]
        item = max(candidates, key=len) if candidates else ""
    if not item:
        # 无引号时退化为"去掉厂商名后的前半句"
        item = re.sub(rf"^{vendor}", "", raw).strip(" ，。")[:40]
    kind = "other"
    template = _DEFAULT_TEMPLATE
    for pattern, tpl in _TEMPLATES:
        if re.search(pattern, raw):
            kind = pattern.split("|")[0]
            template = tpl
            break
    return {"question": template.format(vendor=vendor or "该云", item=item),
            "vendor": vendor, "item": item, "kind": kind, "raw_summary": summary}


def extract_answer(comments: list[dict]) -> dict:
    """从评论里抽根因/修复/验证三段 + commit + 文件。"""
    text = "\n".join((c.get("body") or "") for c in comments)
    out = {"root_cause": "", "fix": "", "verify": "",
           "commits": sorted(set(_COMMIT_RE.findall(text)))[:5],
           "files": sorted(set(_FILE_RE.findall(text)))[:10]}
    for key, pattern in _SECTION_PATTERNS.items():
        m = re.search(pattern, text, re.S)
        if m:
            out[key] = re.sub(r"\s+", " ", m.group(1)).strip()[:600]
    # 兜底：很多 Bug 的评论是一句话说明（没有章节标题），
    # 这种仍然是有价值的人工答案，整段收进 fix，否则会被系统性丢弃。
    if not (out["root_cause"] or out["fix"]):
        flat = re.sub(r"\s+", " ", text).strip()
        if len(flat) >= 20:
            out["fix"] = flat[:600]
    return out


def to_qa(issue: dict) -> dict | None:
    """一条 issue → 一条 QA；无评论/无根因的丢弃（无法作答案）。"""
    q = to_question(issue.get("summary", ""))
    ans = extract_answer(issue.get("comments") or [])
    if not (ans["root_cause"] or ans["fix"]):
        return None
    return {
        "qid": f"jira-{issue.get('key', 'unknown')}",
        "question": q["question"],
        "vendor": q["vendor"],
        "item": q["item"],
        "kind": q["kind"],
        "raw_summary": q["raw_summary"],
        "answer_root_cause": ans["root_cause"],
        "answer_fix": ans["fix"],
        "answer_verify": ans["verify"],
        "evidence": {"commits": ans["commits"], "files": ans["files"],
                     "status": (issue.get("status") or {}).get("name", "")},
        "source": "jira",
        "extracted_at": datetime.now().isoformat(timespec="seconds"),
    }


def build_session() -> "requests.Session":
    """优先用 Cookie（Jira Server 8.13 不支持 PAT），其次 Bearer。"""
    import requests

    session = requests.Session()
    session.headers["Accept"] = "application/json"
    cookie = os.environ.get("JIRA_COOKIE")
    token = os.environ.get("JIRA_TOKEN")
    if cookie:
        session.headers["Cookie"] = cookie
    elif token:
        session.headers["Authorization"] = f"Bearer {token}"
    else:
        raise SystemExit("缺少 JIRA_COOKIE 或 JIRA_TOKEN")
    return session


def fetch_rest(jql: str, limit: int) -> list[dict]:
    """先用 search 拿 key 列表，再逐条取完整评论。

    为什么不直接 search + fields=comment：Jira 8.x 的 search 会截断长评论
    （只回前 N 条/前若干字符），而我们的答案恰恰在长评论里。
    """
    session = build_session()

    keys: list[str] = []
    start = 0
    while len(keys) < limit:
        page = min(50, limit - len(keys))
        resp = session.get(f"{JIRA_BASE}/rest/api/2/search", params={
            "jql": jql, "startAt": start, "maxResults": page,
            "fields": "summary",
        }, timeout=60)
        resp.raise_for_status()
        batch = resp.json().get("issues", [])
        if not batch:
            break
        keys.extend(issue["key"] for issue in batch)
        start += len(batch)
    print(f"  命中 {len(keys)} 条，开始逐条取详情…", flush=True)

    issues: list[dict] = []
    for idx, key in enumerate(keys, 1):
        resp = session.get(f"{JIRA_BASE}/rest/api/2/issue/{key}",
                           params={"fields": "summary,status,comment"}, timeout=60)
        if resp.status_code != 200:
            print(f"    {key} 失败 {resp.status_code}", flush=True)
            continue
        raw = resp.json()
        f = raw.get("fields") or {}
        comments = ((f.get("comment") or {}).get("comments")) or []
        issues.append({
            "key": key,
            "summary": f.get("summary", ""),
            "status": f.get("status") or {},
            "comments": [{"body": c.get("body", "")} for c in comments],
        })
        if idx % 25 == 0:
            print(f"  已取详情 {idx}/{len(keys)}", flush=True)
    return issues


SELFTEST_ISSUES = [
    {
        "key": "SAMPLE-1",
        "summary": "【云资源配置风险】华为云“确保限制RDP、SSH的Internet公网访问”检查项实现有误。",
        "status": {"name": "Verified"},
        "comments": [{"body": "是限制任何来源地址(0.0.0.0)，对目的端口（22、3389）的访问。不看目的ip。"}],
    },
    {
        "key": "SAMPLE-2",
        "summary": "【配置风险】腾讯云 云身份配置风险 检查项 确保为\"root\"帐户启用了多因素认证 有问题",
        "status": {"name": "Verified"},
        "comments": [{"body": "**根因**\n规则读 input.mainInput.users，平台产出键为 user。\n**修复**\nconfigs/rego/ciem_rules/tencent/iam.rego 改读 input.mainInput.user。\n**验证**\n用现场数据求值命中。提交 105e703df。"}],
    },
]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Jira Bug → QA 标注提取")
    parser.add_argument("--rest", action="store_true", help="用 REST API 拉取（需 JIRA_TOKEN）")
    parser.add_argument("--jql", default='project = CSPMPROD AND issuetype = Bug AND status = Verified')
    parser.add_argument("--limit", type=int, default=200)
    parser.add_argument("--from-json", default=None, help="从导出的 issue json 数组提取")
    parser.add_argument("--selftest", action="store_true", help="用内置样例验证提取逻辑")
    parser.add_argument("--out", default=os.path.join(HERE, "jira-qa.jsonl"))
    args = parser.parse_args(argv)

    if args.selftest:
        issues = SELFTEST_ISSUES
    elif args.from_json:
        issues = json.load(open(args.from_json, encoding="utf-8"))
    elif args.rest:
        issues = fetch_rest(args.jql, args.limit)
    else:
        print("需指定 --rest / --from-json / --selftest 之一", file=sys.stderr)
        return 2

    kept = dropped = 0
    with open(args.out, "w", encoding="utf-8") as f:
        for issue in issues:
            qa = to_qa(issue)
            if qa is None:
                dropped += 1
                continue
            f.write(json.dumps(qa, ensure_ascii=False) + "\n")
            kept += 1
    print(f"\n提取 {kept} 条，丢弃 {dropped} 条（无根因/修复可提取）→ {args.out}")

    if args.selftest:
        for line in open(args.out, encoding="utf-8"):
            r = json.loads(line)
            print(f"\n[{r['qid']}] {r['question']}")
            print(f"  根因: {r['answer_root_cause'][:90]}")
            print(f"  证据: commits={r['evidence']['commits']} files={len(r['evidence']['files'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
