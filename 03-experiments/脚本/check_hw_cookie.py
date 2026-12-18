"""华为云 Cookie 自检：复制完先跑这个，过了再灌进 cloud-ai-cli。

为什么要单独做自检：
    盘古 Doer 的鉴权**不是**普通 cookie 就行——CLI 不生成 AK/SK 签名（没有
    Authorization header），完全靠 portal 域自己的 session 放行。而 portal
    对"有 cookie 但 session 已失效"的响应是 302，对"完全没 cookie"才是 403。
    两者的区别必须分清，否则会把"session 过期"误判成"cookie 拿错了"。

用法：
    export HW_COOKIE='_frid=...; vk=...; console_cftk=...; ...'
    python3 check_hw_cookie.py

或直接传参：
    python3 check_hw_cookie.py --cookie-file cookie.txt
"""

import argparse
import os
import re
import sys
import time

# 盘古 Doer 要求的四个关键字段（来自 cloud_ai_cli._hw_headers）
REQUIRED = {
    "console_cftk": "→ HTTP header `cftk`（Doer 的核心凭证）",
    "user_tag": "→ HTTP header `agencyid`",
    "vk": "→ HTTP header `x-aiassist-uuid`",
    "_frid": "→ 浏览器指纹，带时效，复制后要立刻用",
}
OPTIONAL = ["domain_tag", "SessionID", "HWS_ID", "portal_csrf", "_fr_ssid", "cbc-sid"]


def parse_cookie(raw: str) -> dict:
    out = {}
    for part in raw.split(";"):
        part = part.strip()
        if not part or "=" not in part:
            continue
        k, _, v = part.partition("=")
        out[k.strip()] = v.strip()
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="华为云 Cookie 自检")
    ap.add_argument("--cookie-file", default=None, help="从文件读 cookie")
    args = ap.parse_args(argv)

    raw = open(args.cookie_file, encoding="utf-8").read() if args.cookie_file else os.environ.get("HW_COOKIE", "")
    raw = raw.strip()
    if not raw:
        print("用法：export HW_COOKIE='...' 或 --cookie-file cookie.txt", file=sys.stderr)
        return 2

    ck = parse_cookie(raw)
    print(f"解析到 {len(ck)} 个字段")

    missing = [k for k in REQUIRED if not ck.get(k)]
    if missing:
        print("\n❌ 缺关键字段：")
        for k in missing:
            print(f"   {k:16} {REQUIRED[k]}")
        print("\n请从「Doer 对话框里发过消息之后的那条请求」重新复制完整 Cookie。")
        return 1
    print("✅ 四个关键字段齐全")
    for k in OPTIONAL:
        print(f"   {'有' if ck.get(k) else '无'} {k}")

    # 真实连通性校验：带全 header + JSONP 参数
    import requests
    import socket
    import urllib3.util.connection as _uc
    _uc.allowed_gai_family = lambda: socket.AF_INET  # portal 只有 AAAA，必须强制 IPv4

    headers = {
        "accept": "application/json, text/plain, */*",
        "accept-language": "zh-cn",
        "origin": "https://console.huaweicloud.com",
        "referer": "https://console.huaweicloud.com/",
        "agencyid": ck.get("user_tag", ""),
        "cftk": ck.get("console_cftk", ""),
        "x-aiassist-uuid": ck.get("vk", ""),
        "region": "cn-north-4",
        "endpoint-scope": "global",
        "x-language": "zh-cn",
        "x-pangu-version": "20261002",
        "x-service-key": "SmartAdvisor",
        "x-site": "0",
        "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                       "(KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36"),
        "Cookie": "; ".join(f"{k}={v}" for k, v in ck.items()),
    }
    try:
        r = requests.get("https://portal.huaweicloud.com/index/islogin",
                         params={"callback": "cb", "_": int(time.time() * 1000)},
                         headers=headers, timeout=20, allow_redirects=False)
    except Exception as exc:  # noqa: BLE001
        print(f"\n❌ 网络错误：{type(exc).__name__}: {exc}")
        return 1

    print(f"\n/index/islogin → HTTP {r.status_code}")
    if r.status_code == 200:
        m = re.search(r"\((\{.*\})\)", r.text, re.S)
        print("✅ Cookie 有效")
        if m:
            print("   账号信息：", m.group(1)[:200])
        print("\n下一步：")
        print("  cd /home/yuanwu/cspm/tools/cloud-ai-cli")
        print("  ./cloud-ai-cli auth --provider huawei --add '<同一份 cookie>'")
        print("  ./cloud-ai-cli whoami --provider huawei")
        return 0
    if r.status_code in (301, 302, 303, 307, 308):
        print("❌ session 无效（服务端跳登录页）")
        print("   含义：cookie 被识别了，但 portal 域不认这个 session。")
        print("   最常见原因：复制的是 console 页面的广告位/静态请求，不是 Doer 自己的请求。")
        print("\n正确做法：")
        print("  1) 浏览器打开华为云控制台 → 点开右下角「盘古 Doer」对话框")
        print("  2) 在对话框里问一句话（让它真正发一次 send-message）")
        print("  3) F12 → Network → 过滤 'pangudoercoreservice' → 选 send-message 或 conversations")
        print("  4) 右键该请求 → Copy → Copy as cURL，从里面取完整 Cookie 头")
        return 1
    print(f"❌ 非预期状态：{r.text[:200]}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
