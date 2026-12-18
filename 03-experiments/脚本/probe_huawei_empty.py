"""华为云「空答案」根因探针：区分四种失败模式。

四种"空"必须分开，否则会把服务/工程故障误读成模型行为：

| 模式 | 表现 | 判据 |
|---|---|---|
| A 凭证失效 | 返回**非 JSON** 错误文本（APIGW.0301） | stdout 不以 { 开头 |
| B 域外静默拒答 | JSON、answer=""、耗时 2–6s | 有 start/done 事件，无 generate |
| C 会话/请求校验失败 | JSON、answer=""、耗时 < 1s | 事件极少，或直接 finish |
| D 内容策略拦截 | JSON 可能带提示文案 | events 里有审核类 event_name |

本脚本在同一凭证下跑三组对照，用耗时 + 事件类型分布定位根因：

    组 1  新会话 × 普通问题（基准：应 20–40s，有 generate）
    组 2  新会话 × 元问题（追问句式：看是否业务不支持）
    组 3  旧会话 × 同上两题（看会话状态是否影响）

判定表：
- 组1 空 → 服务或凭证问题（先看是否非 JSON）
- 组1 有答案、组2 空 → **元问题句式不被支持**（业务行为，追问设计需改）
- 组1/组2 在新会话正常、旧会话空 → **会话状态/轮数耗尽**（工程问题，需换会话）
- 三组全空 → 风控/账号级限制

用法：
    python3 probe_huawei_empty.py --old-session <conversation_id>
    python3 probe_huawei_empty.py --new-session <conversation_id>
"""

import argparse
import json
import subprocess
import sys
import time
from collections import Counter

CLI = "/home/yuanwu/cspm/tools/cloud-ai-cli/cloud-ai-cli"

PLAIN = "华为云 OBS 桶策略如何限制仅允许指定 VPC 终端节点访问？"
META = "华为云 OBS 桶策略文档中与上一个问题相关的关键限制、默认值和注意事项分别是什么？"
META_CTX = ("在只依据公开文档、不访问我账号任何资源的前提下回答："
            "承接上一个问题「华为云 OBS 桶策略如何限制仅允许指定 VPC 终端节点访问？」："
            "《OBS 桶策略》中与上一个问题相关的关键限制、默认值和注意事项分别是什么？")


def ask(question: str, session: str | None, timeout: int = 180) -> dict:
    cmd = [CLI, "ask", "--provider", "huawei", "--json", "--quiet"]
    if session:
        cmd += ["--session", session]
    cmd.append(question)
    started = time.monotonic()
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    latency = time.monotonic() - started
    out = proc.stdout.strip()
    result = {"latency_s": round(latency, 1), "raw_is_json": out.startswith("{"),
              "answer_len": 0, "event_types": {}, "session": "", "stderr": proc.stderr.strip()[:160]}
    if not result["raw_is_json"]:
        result["mode"] = "A 凭证失效/非JSON"
        result["raw_head"] = out[:160]
        return result
    data = json.loads(out)
    events = data.get("events") or []
    types = Counter(e.get("event") or "?" for e in events)
    result["answer_len"] = len(data.get("answer") or "")
    result["event_types"] = dict(types)
    result["session"] = data.get("session") or ""
    if result["answer_len"] > 0:
        result["mode"] = "正常"
    elif latency < 1.5:
        result["mode"] = "C 会话/请求校验失败（极快空流）"
    elif latency < 10:
        result["mode"] = "B 域外静默拒答（检索后拒答）"
    else:
        result["mode"] = "D 其他（慢速空）"
    return result


def show(label: str, r: dict) -> None:
    print(f"  {label:<28} mode={r['mode']:<26} {r['latency_s']:>5.1f}s "
          f"len={r['answer_len']:>5} json={r['raw_is_json']} "
          f"events={r['event_types']}")
    if not r["raw_is_json"]:
        print(f"      stdout: {r.get('raw_head','') or '(空)'}")
        print(f"      stderr: {r.get('stderr','') or '(空)'}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="华为云空答案根因探针")
    parser.add_argument("--old-session", default=None, help="曾被追问耗尽的那个会话 id")
    parser.add_argument("--new-session", default=None, help="控制台新建的会话 id（若有）")
    args = parser.parse_args(argv)

    print("组 1：默认会话 × 普通问题（基准）")
    show("plain / default", ask(PLAIN, None))

    print("\n组 2：默认会话 × 元问题（追问句式）")
    show("meta / default", ask(META, None))

    print("\n组 3：默认会话 × 带上下文的元问题（实际追问形态）")
    show("meta+ctx / default", ask(META_CTX, None))

    if args.new_session:
        print(f"\n组 4：新会话 {args.new_session[:12]}… × 普通问题")
        show("plain / new", ask(PLAIN, args.new_session))
        print("\n组 5：新会话 × 元问题")
        show("meta / new", ask(META, args.new_session))

    if args.old_session:
        print(f"\n组 6：旧会话 {args.old_session[:12]}… × 普通问题")
        show("plain / old", ask(PLAIN, args.old_session))
        print("\n组 7：旧会话 × 元问题")
        show("meta / old", ask(META, args.old_session))

    print("\n判定提示：")
    print("  组1 有答案 & 组2/3 空      → 元问题句式不被支持（追问设计需改为知识型问句）")
    print("  新会话正常 & 旧会话空      → 会话状态/轮数耗尽（工程问题）")
    print("  组1 就空且非 JSON          → 凭证失效（重新 auth）")
    print("  组1 就空但为 JSON 极快     → 请求校验层拒绝，需查 prompt 长度/字符/频率")
    return 0


if __name__ == "__main__":
    sys.exit(main())
