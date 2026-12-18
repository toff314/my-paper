#!/usr/bin/env python3
"""批量向云厂商 AI 助手提问，收集官方文档 URL 候选。

用法: python3 batch_ask.py <provider> [limit]
输出: results/<provider>.jsonl，每条 {"id","q","answer","refs":[{"title","url","snippet"}]}
已存在的 id 会跳过（可断点续跑）。
"""
import json
import os
import re
import subprocess
import sys

CLI = "/home/yuanwu/cspm/tools/cloud-ai-cli/cloud-ai-cli"
PROMPT = "请用一句话直接回答，并给出依据的华为云/阿里云/腾讯云官方文档链接（只要官方文档域名）："


def walk_refs(obj, out):
    if isinstance(obj, dict):
        if obj.get("url") and obj.get("title"):
            out.append(obj)
        for v in obj.values():
            walk_refs(v, out)
    elif isinstance(obj, list):
        for v in obj:
            walk_refs(v, out)


def ask(provider: str, q: str) -> dict:
    p = subprocess.run(
        [CLI, "ask", "--provider", provider, "--new", "--json", PROMPT + q],
        capture_output=True,
        text=True,
        timeout=200,
    )
    raw = (p.stdout or "") + "\n" + (p.stderr or "")
    i = raw.find('"answer"')
    start = raw.rfind("{", 0, i) if i > 0 else -1
    if start < 0:
        return {"answer": "", "refs": [], "err": raw[-200:]}
    try:
        d = json.loads(raw[start:])
    except Exception:  # noqa: BLE001
        try:
            d = json.loads(raw[start : raw.rfind("}") + 1])
        except Exception:  # noqa: BLE001
            return {"answer": "", "refs": [], "err": "parse_fail"}
    ans = d.get("answer") or ""
    if not ans:
        txt = json.dumps(d, ensure_ascii=False)
        ans = " ".join(re.findall(r'"content":\s*"([^"]{20,})"', txt)[:3])
    refs, seen, out = [], set(), []
    walk_refs(d, refs)
    for r in refs:
        u = r.get("url", "")
        if u in seen:
            continue
        seen.add(u)
        out.append(
            {
                "title": (r.get("title") or "")[:60],
                "url": u,
                "snippet": re.sub(r"\s+", " ", (r.get("content") or r.get("snippet") or ""))[:400],
            }
        )
        if len(out) >= 8:
            break
    return {"answer": re.sub(r"\s+", " ", ans)[:800], "refs": out}


def main() -> int:
    provider = sys.argv[1]
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 999
    items = [json.loads(ln) for ln in open("questions.jsonl", encoding="utf-8") if ln.strip()]
    items = [x for x in items if x["vendor"] == provider][:limit]
    os.makedirs("results", exist_ok=True)
    path = f"results/{provider}.jsonl"
    done = set()
    if os.path.exists(path):
        done = {json.loads(ln)["id"] for ln in open(path, encoding="utf-8") if ln.strip()}
    with open(path, "a", encoding="utf-8") as f:
        for it in items:
            if it["id"] in done:
                continue
            try:
                res = ask(provider, it["q"])
            except Exception as e:  # noqa: BLE001
                res = {"answer": "", "refs": [], "err": str(e)[:200]}
            rec = {"id": it["id"], "q": it["q"], **res}
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            print(f"{it['id']} ok refs={len(res.get('refs', []))}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
