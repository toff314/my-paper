# -*- coding: utf-8 -*-
"""阿里云问答补丁：CLI 会在欢迎帧（Status=done + DefaultPrompts）就结束，
这里跳过欢迎帧，等到真正的内容帧再收集。仅供本任务调用，不改仓库代码。"""
import json
import sys

sys.path.insert(0, "/home/yuanwu/cspm/tools/cloud-ai-cli")
import cloud_ai_cli as C  # noqa: E402


def ask_aliyun(prompt: str, timeout=180):
    key, prov, cookie = C._resolve("aliyun", None)
    d = C._al_handshake(prompt, cookie, None)
    url, payload = C._al_sse(d)
    r = C._al_session(cookie).post(url, headers=d["headers"], data=payload,
                                   stream=True, timeout=(10, timeout))
    if r.status_code >= 400:
        raise RuntimeError(f"SSE HTTP {r.status_code}: {r.text[:200]}")
    r.encoding = "utf-8"
    parts, refs, started = [], [], False
    for line in r.iter_lines(decode_unicode=True):
        if not line or not line.startswith("data:"):
            continue
        raw = line[5:].strip()
        if not raw or raw == "[DONE]":
            continue
        try:
            obj = json.loads(raw)
        except json.JSONDecodeError:
            continue
        content = obj.get("MessageContent") or ""
        if content:
            started = True
            parts.append(content)
        for h in (obj.get("Hits") or []):
            if isinstance(h, dict) and h.get("url"):
                refs.append({"title": h.get("title") or "", "url": h["url"]})
        if started and obj.get("Status") in C.AL_TERMINAL:
            break
        if obj.get("Status") == "error":
            break
    return "".join(parts), refs


if __name__ == "__main__":
    ans, refs = ask_aliyun(sys.argv[1])
    print(ans[:1500])
    for x in refs[:3]:
        print("-", x["url"])
