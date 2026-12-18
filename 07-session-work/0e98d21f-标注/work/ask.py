#!/usr/bin/env python3
"""调用 cloud-ai-cli 提问，只输出精简结果（答案摘要 + 官方文档引用）。

用法:
  python3 ask.py <provider> "<question>" ["<question2>" ...]
输出每条: ANSWER 前 500 字 + REFERENCES(url | 标题 | 片段前 160 字)
"""
import json
import re
import subprocess
import sys

CLI = "/home/yuanwu/cspm/tools/cloud-ai-cli/cloud-ai-cli"
DOMAIN = {
    "aliyun": "help.aliyun.com",
    "tencent": "cloud.tencent.com",
    "huawei": "support.huaweicloud.com",
}


def walk_refs(obj, out):
    if isinstance(obj, dict):
        if obj.get("url") and obj.get("title"):
            out.append(obj)
        for v in obj.values():
            walk_refs(v, out)
    elif isinstance(obj, list):
        for v in obj:
            walk_refs(v, out)


def one(provider: str, q: str) -> None:
    p = subprocess.run(
        [CLI, "ask", "--provider", provider, "--new", "--json", q],
        capture_output=True,
        text=True,
        timeout=180,
    )
    raw = (p.stdout or "") + "\n" + (p.stderr or "")
    i = raw.find('"answer"')
    start = raw.rfind("{", 0, i) if i > 0 else -1
    print("### " + q[:70])
    if start < 0:
        print("FAIL", raw[-300:].replace("\n", " ")[:300])
        print()
        return
    try:
        d = json.loads(raw[start:])
    except Exception:  # noqa: BLE001
        # 容错：截到最后一个 }
        try:
            d = json.loads(raw[start : raw.rfind("}") + 1])
        except Exception:  # noqa: BLE001
            print("PARSE_FAIL")
            print()
            return
    ans = d.get("answer") or ""
    if not ans:
        # huawei --json 结构不同：从 events 里取
        txt = json.dumps(d, ensure_ascii=False)
        m = re.findall(r'"content":\s*"([^"]{20,})"', txt)
        ans = " ".join(m[:3])
    print("ANSWER:", re.sub(r"\s+", " ", ans)[:600])
    refs, seen = [], set()
    walk_refs(d, refs)
    n = 0
    want = DOMAIN.get(provider, "")
    for r in refs:
        u = r.get("url", "")
        if want and want not in u:
            continue
        if u in seen:
            continue
        seen.add(u)
        snip = re.sub(r"\s+", " ", (r.get("content") or r.get("snippet") or ""))[:200]
        print(f"- {r.get('title','')[:40]} | {u}\n    {snip}")
        n += 1
        if n >= 6:
            break
    if n == 0:
        print("- (no ref)")
    print()


def main() -> int:
    provider = sys.argv[1]
    for q in sys.argv[2:]:
        try:
            one(provider, q)
        except Exception as e:  # noqa: BLE001
            print("### " + q[:70])
            print("EXC", e)
            print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
