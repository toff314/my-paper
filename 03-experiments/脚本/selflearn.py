"""追问式自学习采集：从回答派生追问 → 顺着引用抓文档 → 累积知识。

设计意图（对应报告 §3.4「受控教师采集」缺的多轮部分）：
单轮问答只能拿到教师"愿意主动说"的部分；追问能把同一题的知识边界往外推，
而引用文档 URL 是唯一可验证、可离线复核的知识入口。

循环结构：
    round 0：种子问题
    round r：由上一轮回答派生追问（最多 N 条），继续问同一教师
每轮同时：
    1. 抓取回答里引用的官方文档正文（限域白名单 + 礼貌延迟）
    2. 抽取实体（配置键 / 产品名 / 策略名）
    3. 统计知识增量（新增实体、新增文档）

产出：
    trajectory-<provider>.jsonl   每轮问答（问题/答案/引用/派生依据）
    docs/<slug>-<hash>.md         文档正文 + 来源元数据
    knowledge-<provider>.md       累积报告（轮次、实体、文档、增量）

合规：只抓引用里出现的官方帮助文档域；延迟 >= 2s；只存正文用于研究，不二次发布。
"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
CLI = "/home/yuanwu/cspm/tools/cloud-ai-cli/cloud-ai-cli"
DOCS_DIR = os.path.join(HERE, "docs")

# 只允许抓这些官方文档域（与教师引用域一致）
ALLOWED_DOC_DOMAINS = (
    "help.aliyun.com",
    "www.aliyun.com",
    "cloud.tencent.com",
    "support.huaweicloud.com",
    "www.huaweicloud.com",
)

# 追问里不要重复问的虚词
_STOP = {"the", "and", "for", "with", "cloud", "com", "product", "document"}

# 条件展开型追问的触发词
_CONDITION_RE = re.compile(r"(?:取决于|需要|前提是|前提条件|建议|注意|限制)[^。；;]{2,30}")
# 反引号里的配置键/参数
_BACKTICK_RE = re.compile(r"`([A-Za-z0-9_.:\-/]{2,40})`")
# 产品名/专有名词（连续英文词，首字母大写或含大写缩写）
_PROPER_RE = re.compile(r"\b([A-Z][A-Za-z0-9]{1,}(?:\s+[A-Z][A-Za-z0-9]{1,}){0,2})\b")
# 中文能力/策略/规则类复合词
_CN_TERM_RE = re.compile(r"([\u4e00-\u9fa5]{2,8}(?:策略|规则|配置项|检查项|能力|权限|终端节点|白名单))")


def ask(provider: str, question: str, timeout: int = 180) -> dict:
    """调用 cloud-ai-cli，返回 {answer, references, latency_s, ok, error}。"""
    started = time.monotonic()
    proc = subprocess.run(
        [CLI, "ask", "--provider", provider, "--json", "--quiet", question],
        capture_output=True, text=True, timeout=timeout,
    )
    latency = time.monotonic() - started
    out = proc.stdout.strip()
    if not out.startswith("{"):
        return {"answer": "", "references": [], "latency_s": round(latency, 1),
                "ok": False, "error": (out or proc.stderr.strip())[:300]}
    try:
        data = json.loads(out)
    except json.JSONDecodeError as exc:
        return {"answer": "", "references": [], "latency_s": round(latency, 1),
                "ok": False, "error": f"json: {exc}"}
    answer = data.get("answer") or ""
    return {"answer": answer, "references": data.get("references") or [],
            "latency_s": round(latency, 1), "ok": bool(answer), "error": ""}


def extract_entities(text: str) -> set[str]:
    """从答案里抽实体：配置键、产品名、中文策略词。"""
    ents: set[str] = set()
    for m in _BACKTICK_RE.finditer(text):
        ents.add(m.group(1))
    for m in _PROPER_RE.finditer(text):
        term = m.group(1).strip()
        if term.lower() not in _STOP and len(term) > 2:
            ents.add(term)
    for m in _CN_TERM_RE.finditer(text):
        ents.add(m.group(1))
    return ents


def derive_followups(answer: str, refs: list[dict], known: set[str],
                     max_n: int = 3) -> list[dict]:
    """按三类缺口派生追问：证据缺口 / 条件展开 / 新实体定义。

    返回 [{"question":..., "basis": "证据缺口|条件展开|实体定义", "from": ...}]
    """
    out: list[dict] = []
    seen: set[str] = set()

    # ① 证据缺口：引用了但正文没展开的文档
    for ref in refs:
        title = (ref.get("title") or "").strip()
        if not title or title in seen:
            continue
        if title in answer:  # 已在正文展开，不算缺口
            continue
        seen.add(title)
        out.append({"question": f"《{title}》中与上一个问题相关的关键限制、默认值和注意事项分别是什么？",
                    "basis": "证据缺口", "from": title})
        if len(out) >= max_n:
            return out

    # ② 条件展开：答案里的"取决于/需要/前提"短语
    for m in _CONDITION_RE.finditer(answer):
        phrase = m.group(0).strip()
        if phrase in seen or len(phrase) < 6:
            continue
        seen.add(phrase)
        out.append({"question": f"关于「{phrase}」，具体有哪些取值、默认值，以及不满足时会怎样？",
                    "basis": "条件展开", "from": phrase})
        if len(out) >= max_n:
            return out

    # ③ 新实体定义：本轮新出现、且答案未解释的实体
    for ent in sorted(extract_entities(answer) - known):
        if ent in seen:
            continue
        seen.add(ent)
        out.append({"question": f"{ent} 是什么？它与同类能力在其他云上的对应项有什么差异？",
                    "basis": "实体定义", "from": ent})
        if len(out) >= max_n:
            break
    return out


def doc_allowed(url: str) -> bool:
    m = re.match(r"https?://([^/]+)/", url or "")
    return bool(m) and any(m.group(1).endswith(d) for d in ALLOWED_DOC_DOMAINS)


def fetch_doc(url: str) -> tuple[str, str]:
    """抓官方文档正文（去标签），返回 (text, error)。"""
    import requests

    headers = {"User-Agent": "cspm-vecd-research/1.0 (mailto:research@example.com)"}
    try:
        resp = requests.get(url, headers=headers, timeout=30)
        resp.raise_for_status()
    except Exception as exc:  # noqa: BLE001 - 单篇失败不该中断采集
        return "", f"{type(exc).__name__}: {exc}"
    html = resp.text
    html = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", html)
    text = re.sub(r"(?s)<[^>]+>", " ", html)
    text = re.sub(r"&nbsp;?", " ", text)
    text = re.sub(r"&[a-z]+;", " ", text)
    text = re.sub(r"[ \t\r\f\v]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return text, ""


def save_doc(url: str, title: str, text: str) -> str:
    os.makedirs(DOCS_DIR, exist_ok=True)
    digest = hashlib.sha1(url.encode("utf-8")).hexdigest()[:12]
    slug = re.sub(r"[^a-z0-9]+", "-", (title or "doc").lower())[:40].strip("-") or "doc"
    path = os.path.join(DOCS_DIR, f"{slug}-{digest}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"---\nurl: {url}\ntitle: {title}\nfetched_at: {datetime.now().isoformat(timespec='seconds')}\nchars: {len(text)}\n---\n\n{text}\n")
    return path


def run(provider: str, seed: str, rounds: int, followups_per_round: int,
        fetch_docs: bool, doc_delay: float) -> int:
    traj_path = os.path.join(HERE, f"trajectory-{provider}.jsonl")
    known: set[str] = set()
    docs: dict[str, str] = {}      # url -> path
    stats: list[dict] = []

    queue = [{"question": seed, "basis": "seed", "from": ""}]
    for round_idx in range(rounds):
        if not queue:
            print(f"[round {round_idx}] 队列为空，提前结束", flush=True)
            break
        item = queue.pop(0)
        print(f"[round {round_idx}] {item['basis']}｜{item['question'][:60]}…", flush=True)
        result = ask(provider, item["question"])
        ents = extract_entities(result["answer"])
        new_ents = ents - known
        known |= ents

        new_docs = 0
        if fetch_docs:
            for ref in result["references"]:
                url = ref.get("url") or ""
                if not url or url in docs or not doc_allowed(url):
                    continue
                text, err = fetch_doc(url)
                if text and len(text) > 400:
                    docs[url] = save_doc(url, ref.get("title") or "", text)
                    new_docs += 1
                    time.sleep(doc_delay)
                else:
                    print(f"          跳过文档（{err or 'too short'}）: {url[:70]}", flush=True)

        record = {
            "round": round_idx,
            "asked_at": datetime.now().isoformat(timespec="seconds"),
            "provider": provider,
            "question": item["question"],
            "basis": item["basis"],
            "derived_from": item["from"],
            "answer": result["answer"],
            "references": result["references"],
            "latency_s": result["latency_s"],
            "ok": result["ok"],
            "error": result["error"],
            "entities_total": len(ents),
            "entities_new": sorted(new_ents)[:30],
            "docs_new": new_docs,
        }
        with open(traj_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")

        stats.append({"round": round_idx, "basis": item["basis"],
                      "answer_chars": len(result["answer"]),
                      "refs": len(result["references"]),
                      "entities": len(ents), "new_entities": len(new_ents),
                      "docs_new": new_docs, "latency": result["latency_s"]})
        print(f"          答案 {len(result['answer'])} 字｜引用 {len(result['references'])}"
              f"｜实体 {len(ents)}(+{len(new_ents)})｜新文档 {new_docs}", flush=True)

        # 派生下一轮追问
        queue.extend(derive_followups(result["answer"], result["references"], known,
                                      max_n=followups_per_round))

    write_report(provider, seed, stats, known, docs, traj_path)
    return 0


def write_report(provider: str, seed: str, stats: list[dict], known: set[str],
                 docs: dict[str, str], traj_path: str) -> None:
    lines = [f"# 追问式自学习报告｜{provider}", "",
             f"- 种子问题：{seed}",
             f"- 轮次：{len(stats)}",
             f"- 累积唯一实体：{len(known)}",
             f"- 累积文档：{len(docs)}",
             f"- 轨迹：`{os.path.basename(traj_path)}`", "",
             "| 轮 | 派生依据 | 答案字数 | 引用数 | 实体(新增) | 新文档 | 耗时 |",
             "|---|---|---|---|---|---|---|"]
    for s in stats:
        lines.append(f"| {s['round']} | {s['basis']} | {s['answer_chars']} | {s['refs']} "
                     f"| {s['entities']}(+{s['new_entities']}) | {s['docs_new']} | {s['latency']}s |")
    if docs:
        lines += ["", "## 已入库文档", ""]
        for url, path in docs.items():
            lines.append(f"- [{os.path.basename(path)}](docs/{os.path.basename(path)}) ← {url}")
    path = os.path.join(HERE, f"knowledge-{provider}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"\n报告：{path}", flush=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="追问式自学习采集")
    parser.add_argument("--provider", required=True, choices=["aliyun", "tencent", "huawei"])
    parser.add_argument("--seed", required=True, help="种子问题")
    parser.add_argument("--rounds", type=int, default=4, help="总轮次（含种子）")
    parser.add_argument("--followups", type=int, default=2, help="每轮最多派生几条追问")
    parser.add_argument("--no-fetch", action="store_true", help="不抓文档")
    parser.add_argument("--doc-delay", type=float, default=2.0, help="文档抓取间隔秒")
    args = parser.parse_args(argv)
    return run(args.provider, args.seed, args.rounds, args.followups,
               not args.no_fetch, args.doc_delay)


if __name__ == "__main__":
    sys.exit(main())
