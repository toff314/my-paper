"""批量生成 100 条声明级标注 + 双人独立仲裁表。

产出两个文件：
    1. annotations-100.jsonl       我方标注（含冲突类型判断，供对比）
    2. adjudication-100.md         给两位标注员的独立标注表（**不含**我方判断，避免锚定）

抽样策略：四家各 25 条（华为/AWS/阿里/腾讯），优先选有可执行证据（commit/文件）的 E3 样本，
          保证答案可追溯。

声明拆分规则：按句末标点与换行切分，过滤 <10 字的碎片，保留来源（根因/修复/验证）。

冲突类型判定（规则，后续人工复核）：
    - 文案/名称指向别家云      → 产品映射错误
    - 默认值/端口/数值不符      → 事实互斥
    - 字段缺失/未显示/粒度不足  → 粒度不同
    - 判定条件与语义不符        → 判据错位（报告新增第 2 类）
    - 版本/生效期差异          → 版本不同
"""

import json
import os
import random
import re
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "jira-qa-all-vendor.jsonl")
OUT_ANN = os.path.join(HERE, "annotations-100.jsonl")
OUT_SHEET = os.path.join(HERE, "adjudication-100.md")

VENDORS = ["华为云", "AWS", "阿里云", "腾讯云"]
PER_VENDOR = 25
random.seed(20261029)

SENT_SPLIT = re.compile(r"[。；\n]+")
OTHER_CLOUD = re.compile(r"阿里云|腾讯云|华为云|AWS|Azure|GCP|OCI|alibaba|tencent|huawei|actiontrail|ram|iam|cam")

# 脱敏：账号/桶/实例/内网 IP 等
SCRUB = [
    (re.compile(r"\b\d{12}\b"), "[ACCOUNT_ID]"),
    (re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"), "[IP]"),
    (re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I), "[ID]"),
    (re.compile(r"\b[0-9a-f]{32}\b"), "[HASH32]"),
]


def scrub(text: str) -> str:
    for pat, rep in SCRUB:
        text = pat.sub(rep, text or "")
    return text


def split_claims(text: str, source: str, start: int = 1) -> list[dict]:
    """按句切分原子声明。"""
    out, cid = [], start
    for seg in SENT_SPLIT.split(text or ""):
        seg = re.sub(r"^[\s\-\*\d\.、]+", "", seg).strip()
        seg = re.sub(r"\{\{|\}\}", "", seg)
        seg = re.sub(r"^【[^】]{1,8}】\s*", "", seg)   # 去掉【问题】【修复】这类标签
        seg = re.sub(r"\s+", " ", seg)
        if len(seg) < 12 or len(seg) > 300:
            continue
        out.append({"cid": f"c{cid}", "text": seg[:300],
                    "evidence_anchor": source, "support": "supported"})
        cid += 1
    return out


def judge_conflict(row: dict) -> tuple[list[str], str]:
    """规则判定冲突类型 + 说明。"""
    v = row.get("vendor", "")
    blob = " ".join([row.get("raw_summary", ""), row.get("answer_root_cause", ""),
                     row.get("answer_fix", "")])
    types, notes = [], []

    others = [o for o in ("阿里云", "腾讯云", "华为云", "AWS") if o != v]
    if any(o in blob for o in others) or re.search(r"沿用|复制|写的是|Alibaba|RAM|IAM|CAM", blob):
        types.append("产品映射错误")
        notes.append(f"{v} 的单子里出现别家云文案/路径/名称")

    if re.search(r"默认(端口|值|配置)|字符串|数字类型|比对.*\d|27017|8635", blob):
        types.append("事实互斥")
        notes.append("默认值或数值比对与厂商实际不符")

    if re.search(r"未显示|不显示|缺失|字段.*(空|没有)|粒度|只有一句|无法据", blob):
        types.append("粒度不同")
        notes.append("字段缺失或答案粒度不足以执行")

    if re.search(r"实现有误|判据|判定条件.*(写成|改为)|恒为|永不命中|恒判", blob):
        types.append("判据错位")
        notes.append("判定条件与检查项语义不一致")

    if re.search(r"弃用|已下线|不再支持|新版.*旧版|旧版.*新版|生效日期|version\s*[vV]?\d", blob) \
            and not re.search(r"release/\d", blob):
        types.append("版本不同")
        notes.append("涉及接口/规则版本或生效期差异")

    if not types:
        types = ["证据不足"]
        notes = ["根因/证据未明确指向某一类冲突"]
    return list(dict.fromkeys(types)), "；".join(dict.fromkeys(notes))


META_NOISE = re.compile(
    r"commit|提交|分支|branch|release/|推送|PR\b|单测|用例|cspm\.bundle|镜像|生效说明|验证通过$"
    r"|\.go\b|\.rego\b|\.yaml\b|\.yml\b|internal/|configs/|platform/|pkg/|h3\.|#\s*\d")


def pick_gold(row: dict) -> str:
    """一句话 gold：从修复/根因里挑**描述事实**的句子，跳过 commit/分支/发布这类元数据。"""
    cands = []
    for field in ("answer_fix", "answer_root_cause"):
        for seg in SENT_SPLIT.split(row.get(field) or ""):
            seg = re.sub(r"^[\s\-\*\d\.、]+", "", seg).strip()
            seg = re.sub(r"\{\{|\}\}", "", seg)
            seg = re.sub(r"\s+", " ", seg)
            if not (15 <= len(seg) <= 220):
                continue
            if META_NOISE.search(seg):
                continue
            # 优先包含"应/需/改为/判定/默认/是"这类陈述句
            score = 2 if re.search(r"应|需|改为|判定|默认|指的是|才是|即为", seg) else 1
            cands.append((score, len(seg), seg))
    if cands:
        cands.sort(key=lambda x: (-x[0], -x[1]))
        return cands[0][2]
    return (row.get("answer_fix") or row.get("answer_root_cause") or "")[:150]


UI_NOISE = re.compile(
    r"显示|页面|列表|排序|颜色|重复|按钮|弹窗|提示语|中文|英文|翻译|样式|布局|分页|筛选|导出")
KNOW_KIND = {"实现有误", "检查结果", "修复建议", "描述信息?", "描述需优化"}


def is_knowledge(row: dict) -> bool:
    """只保留"云语义/知识"类工单，排除 UI 与流程类。"""
    text = row.get("raw_summary", "") + row.get("question", "")
    if UI_NOISE.search(row.get("raw_summary", "")):
        return False
    if "资产中心" in text and not re.search(r"防火墙|安全组|acl|规则", text):
        return False
    # 引号内的检查项名过短，说明该单没有可辨识的控制目标，不适合做知识标注
    quoted = re.findall(r"[“\"]([^”\"]{2,60})[”\"]", text)
    if quoted and max(len(q) for q in quoted) < 8:
        return False
    return True


def sample(rows: list[dict]) -> list[dict]:
    by_vendor = defaultdict(list)
    for r in rows:
        if r.get("vendor") in VENDORS and is_knowledge(r):
            by_vendor[r["vendor"]].append(r)
    picked = []
    for v in VENDORS:
        pool = by_vendor[v]
        e3 = [r for r in pool if r["evidence"]["commits"] or r["evidence"]["files"]]
        random.shuffle(e3)
        picked.extend(e3[:PER_VENDOR] if len(e3) >= PER_VENDOR else e3)
        if len(picked) < PER_VENDOR * (VENDORS.index(v) + 1):
            rest = [r for r in pool if r not in e3]
            random.shuffle(rest)
            picked.extend(rest[: PER_VENDOR - len(e3)])
    return picked


def main() -> int:
    rows = [json.loads(l) for l in open(SRC, encoding="utf-8") if l.strip()]
    picked = sample(rows)
    print(f"抽样 {len(picked)} 条: {dict(Counter(r['vendor'] for r in picked))}")

    anns = []
    for idx, r in enumerate(picked, 1):
        claims = split_claims(r.get("answer_root_cause", ""), "根因")
        claims += split_claims(r.get("answer_fix", ""), "修复", start=len(claims) + 1)
        if not claims:
            continue
        types, note = judge_conflict(r)
        gold = scrub(pick_gold(r))
        raw_q = re.sub(r"^【[^】]+】\s*", "", r.get("raw_summary", "")).strip()
        ann = {
            "annot_id": f"B-{idx:03d}",
            "qid": r["qid"].replace("jira-CSPMPROD-", "J"),
            "vendor": r["vendor"],
            "kind": r["kind"],
            "question": scrub(raw_q),          # 原始工单标题：不做改写，避免引入错误
            "question_rewritten": scrub(r["question"]),
            "answerability": "可答",
            "evidence_level": "E3" if (r["evidence"]["commits"] or r["evidence"]["files"]) else "E2",
            "atomic_claims": [{**c, "text": scrub(c["text"])} for c in claims[:8]],
            "conflict_types": types,
            "conflict_note": note,
            "gold_candidate": gold,   # 仅供参照，最终 gold 由仲裁员独立撰写
            "evidence_refs": {
                "commits": [c[:8] for c in r["evidence"]["commits"][:2]],
                "files": [f.split("/")[-1] for f in r["evidence"]["files"][:2]],
            },
            "annotator": "AI",
            "arbiter_a": None, "arbiter_b": None,
        }
        anns.append(ann)

    for i, a in enumerate(anns, 1):      # 统一重编号，避免跳号
        a["annot_id"] = f"B-{i:03d}"
    with open(OUT_ANN, "w", encoding="utf-8") as f:
        for a in anns:
            f.write(json.dumps(a, ensure_ascii=False) + "\n")

    # 双人独立标注表：只给题目与原始答案，隐藏我方判断
    with open(OUT_SHEET, "w", encoding="utf-8") as f:
        f.write("# 双人独立标注表（100 条）\n\n")
        f.write("> 规则：**不要互相讨论**；每条只需填两栏：冲突类型 + 一句话 gold。\n")
        f.write("> 冲突类型可选：产品映射错误 / 条件不同 / 事实互斥 / 粒度不同 / 版本不同 / 证据不足 / 问题重解释\n\n")
        f.write("| # | 云 | 题目 | 冲突类型（七选一） | 你的 gold（一句话） |\n")
        f.write("|---|---|---|---|---|\n")
        for a in anns:
            q = a["question"].replace("|", "\\|")[:70]
            f.write(f"| {a['annot_id']} | {a['vendor']} | {q} | | |\n")
        f.write("\n---\n\n## 逐条原文（供判断，已脱敏）\n\n")
        for a in anns:
            f.write(f"### {a['annot_id']}｜{a['vendor']}｜{a['kind']}\n\n")
            f.write(f"**问题**：{a['question']}\n\n")
            f.write("**声明**：\n")
            for c in a["atomic_claims"]:
                f.write(f"- ({c['evidence_anchor']}) {c['text']}\n")
            f.write("\n**冲突类型**：________   **一句话 gold**：________\n\n")

    print(f"\n我方标注 → {OUT_ANN}")
    print(f"仲裁表   → {OUT_SHEET}")
    print("\n冲突类型分布:", dict(Counter(t for a in anns for t in a["conflict_types"]).most_common()))
    print("\n样例 3 条：")
    for a in anns[:3]:
        print(f"  [{a['annot_id']}] {a['vendor']}｜{a['question'][:56]}")
        print(f"     类型={a['conflict_types']}｜声明 {len(a['atomic_claims'])} 条")
        print(f"     gold={a['gold_candidate'][:80]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
