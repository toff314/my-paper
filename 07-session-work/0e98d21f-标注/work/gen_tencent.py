#!/usr/bin/env python3
"""生成 annotated/tencent.jsonl（K-026~K-050），并把选定证据页落到 pages_tencent/K-0xx.txt。

每条 quote 由源页文本按 (锚点行, 行数, 起始标记, 结束标记) 机械截取，保证与抓取正文逐字一致。
"""
import json
import os
import re

W = os.path.dirname(os.path.abspath(__file__))
PG = os.path.join(W, "pages_tencent")
OUT = os.path.join(W, "annotated")
TODAY = "2026-10-29"


def norm(s: str) -> str:
    s = s.replace("\u3000", " ")
    s = s.replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u00a0", " ")
    return re.sub(r"\s+", "", s)


def load(src: str) -> str:
    return open(os.path.join(PG, src + ".txt"), encoding="utf-8").read()


def page_body(text: str) -> str:
    """去掉 URL 头，并移除仅含零宽/占位符的表格空单元格行（\ufeff / \u200b）。"""
    lines = text.split("\n")[2:]
    keep = [ln for ln in lines if ln.strip("\ufeff\u200b \t") != ""]
    return "\n".join(keep)


def pick(src: str, anchor: str, nlines: int, start: str | None, end: str | None) -> str:
    lines = page_body(load(src)).split("\n")
    idx = [i for i, ln in enumerate(lines) if anchor in ln]
    assert idx, f"anchor not found: {src} {anchor}"
    seg = "".join(ln.strip() for ln in lines[idx[0] : idx[0] + nlines])
    if start:
        a = seg.index(start)
        seg = seg[a:]
    if end:
        b = seg.index(end) + len(end)
        seg = seg[:b]
    return seg


R = []  # (id, src, url, anchor, nlines, start, end, record_fields)


def rec(i, vendor, product, domain, q, a, cond, url, quote, cwa, ctype, wao, diff, stab):
    return {
        "id": i,
        "vendor": vendor,
        "product": product,
        "security_domain": domain,
        "question": q,
        "answer": a,
        "conditions": cond,
        "evidence_url": url,
        "evidence_quote": quote,
        "common_wrong_answer": cwa,
        "conflict_type": ctype,
        "evidence_accessed_at": TODAY,
        "wrong_answer_origin": wao,
        "difficulty": diff,
        "fact_stability": stab,
        "annotator": "fabric",
        "reviewer": "无",
        "review_status": "linted",
        "pilot_error_rate": "无（待试点）",
        "conflict_with": "无",
    }


SPEC = [
    # id, src, url, anchor, nlines, start, end, 记录
    (
        "K-026", "K-026", "https://cloud.tencent.com/document/product/598/13665",
        "您注册的腾讯云账号身份为", 1, "您注册的腾讯云账号身份为", "协助您。",
        dict(product="CAM", domain="身份与权限",
             question="腾讯云主账号本身是否属于 CAM 子用户？",
             answer="不属于：主账号是注册即拥有名下全部资源的账号身份，子用户由主账号在 CAM 中创建并完全归属于该主账号。",
             conditions="无",
             cwa="属于，主账号就是一个拥有全部权限的 CAM 用户（相当于把云厂商的 root 账号当成 IAM 用户）",
             ctype="无", wao="常识推断", diff="中", stab="静态事实"),
    ),
    (
        "K-027", "T027b", "https://cloud.tencent.com/document/product/598/10600",
        "新建子用户/用户组时", 1, None, None,
        dict(product="CAM", domain="身份与权限",
             question="腾讯云新建的 CAM 子用户默认拥有什么权限？",
             answer="默认没有任何权限，必须由主账号或管理员为其绑定策略后才能操作云资源。",
             conditions="指新建后未做任何授权操作的子用户",
             cwa="新建子用户会继承主账号的默认策略，登录后即可直接操作云资源",
             ctype="无", wao="常识推断", diff="易", stab="静态事实"),
    ),
    (
        "K-028", "K-028", "https://cloud.tencent.com/document/product/598/54591",
        "其中子用户和协作者的区别", 1, "其中子用户和协作者的区别", "腾讯云主账号。",
        dict(product="CAM", domain="身份与权限",
             question="腾讯云 CAM 中的协作者指的是哪种身份？",
             answer="本身就是另一个腾讯云主账号、被添加为当前主账号子账号的账号，可在自身主账号与协作者身份之间切换。",
             conditions="无",
             cwa="协作者是本账号下新建的子用户，只是名称不同（类似于企业微信子用户）",
             ctype="无", wao="盲答", diff="中", stab="静态事实"),
    ),
    (
        "K-029", "T029c", "https://cloud.tencent.com/document/product/1312/48197",
        "指定临时访问凭证的有效期", 1, None, None,
        dict(product="STS", domain="身份与权限",
             question="腾讯云 STS 的 AssumeRole 接口，DurationSeconds 最长可以设置为多少秒？",
             answer="43200 秒（12 小时），默认值为 7200 秒。",
             conditions="接口为 AssumeRole（申请扮演角色临时访问凭证）；GetFederationToken 等其他接口的上限不同",
             cwa="最长 7200 秒（2 小时），默认 1800 秒",
             ctype="条件不同", wao="常识推断", diff="难", stab="静态事实"),
    ),
    (
        "K-030", "K-030", "https://cloud.tencent.com/document/product/598/36249",
        "如果不修改密码规则", 1, "该任务指导您", "则应用默认设置。",
        dict(product="CAM", domain="身份与权限",
             question="腾讯云 CAM 未修改密码规则时，子用户的登录密码是否已受一套默认规则约束？",
             answer="受约束：未修改即应用默认设置，默认要求包含大写字母、小写字母、数字、特殊字符四类且最短 8 个字符。",
             conditions="仅对使用登录密码的子用户生效；企业微信扫码子用户与协作者不受该规则限制",
             cwa="默认未启用密码规则，需要主账号先到“用户设置-密码规则”手动开启后才生效",
             ctype="无", wao="检查项", diff="中", stab="可变默认值"),
    ),
    (
        "K-031", "K-031", "https://cloud.tencent.com/document/product/436/13312",
        "存储桶访问权限默认为私有读写", 1, None, None,
        dict(product="COS", domain="对象存储公共访问",
             question="腾讯云 COS 存储桶创建后的默认访问权限是什么？",
             answer="私有读写，即只有存储桶创建者及有授权的账号对该桶内对象有读写权限。",
             conditions="指存储桶的公共权限配置项；用户权限另行单独授予",
             cwa="公有读私有写，方便创建后直接用链接访问对象",
             ctype="无", wao="他云做法", diff="易", stab="静态事实"),
    ),
    (
        "K-032", "K-031", "https://cloud.tencent.com/document/product/436/13312",
        "存储桶的命名由存储桶名称", 1, None, None,
        dict(product="COS", domain="对象存储公共访问",
             question="腾讯云 COS 存储桶名称必须以什么格式命名？",
             answer="必须由自定义的 BucketName 与 APPID 以中划线相连组成，格式为 <BucketName-APPID>（如 examplebucket-1250000000）。",
             conditions="无",
             cwa="直接用全局唯一的自定义名称即可，不需要在名称里带 APPID 后缀",
             ctype="无", wao="他云做法", diff="易", stab="静态事实"),
    ),
    (
        "K-033", "T032c", "https://cloud.tencent.com/document/product/436/13313",
        "List Bucket 不受", 1, None, None,
        dict(product="COS", domain="对象存储公共访问",
             question="腾讯云 COS 的子账号能否通过策略被限定为只列出指定的部分存储桶？",
             answer="不能：List Bucket 不受存储桶权限分配限制，无法把子账号限定为只查询某些特定存储桶。",
             conditions="指调用 List Bucket（GET Service）列举存储桶这一操作；桶内对象的读写仍受桶权限与策略控制",
             cwa="可以，只要在桶级策略里只给指定存储桶授予 ListBucket 权限，子账号就只能列出这些桶",
             ctype="无", wao="检查项", diff="难", stab="静态事实"),
    ),
    (
        "K-034", "K-034", "https://cloud.tencent.com/document/product/436/16920",
        "目前只有 XML API", 1, None, None,
        dict(product="COS", domain="对象存储公共访问",
             question="腾讯云 COS 日志存储会记录通过 JSON API 发起的存储桶访问请求吗？",
             answer="不会：只有 XML API 及其 SDK、工具发起的访问才会被记录，JSON API 的访问不记录日志。",
             conditions="无",
             cwa="只要开启了日志存储，所有 API（含 JSON API）的存储桶访问都会被记录",
             ctype="无", wao="盲答", diff="难", stab="静态事实"),
    ),
    (
        "K-035", "K-035", "https://cloud.tencent.com/document/product/436/6224",
        "假设您通过主账号（APPID 为1250000000）", 2, None, None,
        dict(product="COS", domain="对象存储公共访问",
             question="腾讯云 COS 存储桶的默认访问域名格式是什么？",
             answer="<BucketName-APPID>.cos.<地域简称>.myqcloud.com，由系统按存储桶名称和地域自动生成。",
             conditions="不同地域对应不同地域简称；全球加速域名为 <BucketName-APPID>.cos.accelerate.myqcloud.com",
             cwa="<BucketName>.cos.<地域>.myqcloud.com，桶名后不需要拼 APPID",
             ctype="无", wao="他云做法", diff="中", stab="静态事实"),
    ),
    (
        "K-036", "A11937", "https://cloud.tencent.com/document/product/629/11937",
        "不需要。您无需进行任何操作", 1, "不需要。", "查看账号活动。",
        dict(product="CloudAudit", domain="日志与审计",
             question="腾讯云操作审计（CloudAudit）是否需要用户先手动开通才能查看账号的操作活动？",
             answer="不需要：未做任何设置即可查看账号活动，事件历史记录本身不产生费用。",
             conditions="指控制台/API 可查的事件历史记录；要把日志长期投递到 COS/CLS/CKafka 仍需自行创建跟踪集",
             cwa="默认未开启，必须手动开通云审计并创建跟踪集后才会记录操作",
             ctype="无", wao="检查项", diff="中", stab="静态事实"),
    ),
    (
        "K-037", "T037b", "https://cloud.tencent.com/document/product/614/41035",
        "存储时间：默认为30天", 1, "存储时间：默认为30天", "自动清除。",
        dict(product="CLS", domain="日志与审计",
             question="腾讯云 CLS 新建日志主题的日志存储时间默认是多少天？",
             answer="30 天，到期后日志自动清除，存储时间可自定义修改。",
             conditions="指创建日志主题时的“日志保存策略-存储时间”默认值",
             cwa="默认永久保存，需要自己设置过期天数",
             ctype="事实互斥", wao="他云做法", diff="易", stab="静态事实"),
    ),
    (
        "K-038", "K-038", "https://cloud.tencent.com/document/product/682/18933",
        "创建流日志后，系统将自动采集", 1, None, "日志服务 CLS 。",
        dict(product="VPC", domain="日志与审计",
             question="腾讯云网络流日志采集到的流量日志最终存储在哪里？",
             answer="日志服务 CLS 的主题中：系统自动采集后把日志投递并存储到 CLS，每个弹性网卡对应唯一的日志流。",
             conditions="需先授权流日志访问 CLS 权限，并准备好 CLS 日志主题",
             cwa="存储在流日志自身的存储空间里，或直接投递到 COS 存储桶",
             ctype="无", wao="他云做法", diff="中", stab="静态事实"),
    ),
    (
        "K-039", "T039b", "https://cloud.tencent.com/document/product/629/60625",
        "消息队列 CKafka：", 1, None, None,
        dict(product="CloudAudit", domain="日志与审计",
             question="腾讯云操作审计的跟踪集可以把日志投递到哪几类存储？",
             answer="三类：COS 存储桶、日志服务 CLS、消息队列 CKafka。",
             conditions="无",
             cwa="只有 COS 存储桶和 CLS 日志服务两种投递位置",
             ctype="无", wao="盲答", diff="中", stab="静态事实"),
    ),
    (
        "K-040", "K-040", "https://cloud.tencent.com/document/product/236/81406",
        "SQL 分析：数据库智能管家", 1, None, None,
        dict(product="CDB", domain="日志与审计",
             question="开通腾讯云 SQL 洞察（原数据库审计）时，SQL 分析选项的默认状态是什么？",
             answer="默认打开，即默认启用 DBbrain 的 SQL 分析能力，可手动关闭。",
             conditions="指开通审计服务时“高阶性能分析设置”中的 SQL 分析开关；已开启数据安全审计的实例规则审计受限",
             cwa="默认关闭，需要额外勾选才会启用 SQL 分析",
             ctype="无", wao="常识推断", diff="中", stab="可变默认值"),
    ),
    (
        "K-041", "T041b", "https://cloud.tencent.com/document/product/573/120767",
        "为避免误删除操作", 1, None, "取消删除操作。",
        dict(product="KMS", domain="加密与密钥",
             question="腾讯云 KMS 密钥计划删除的等待期可以设置为多少天？",
             answer="7 到 30 天，在区间内指定天数，等待期内可取消删除。",
             conditions="无",
             cwa="计划删除的等待期固定为 7 天，不可自行指定天数",
             ctype="无", wao="常识推断", diff="易", stab="静态事实"),
    ),
    (
        "K-042", "K-042", "https://cloud.tencent.com/document/product/573/34388",
        "CMK 存储", 5, None, None,
        dict(product="KMS", domain="加密与密钥",
             question="腾讯云 KMS 的云产品托管密钥（云产品密钥）在 CMK 存储上是否收费？",
             answer="免费：云产品密钥不计 CMK 存储费用，只有用户自建密钥按 0.4 元/个/天 计费。",
             conditions="该计费口径出自标准版（2023-03-17 起停止新购）；在售专业版为 7,699 元/月，含 1,000 个 CMK",
             cwa="云产品托管密钥与用户自建密钥同价，按 0.4 元/个/天 收取 CMK 存储费",
             ctype="无", wao="盲答", diff="难", stab="可变默认值"),
    ),
    (
        "K-043", "T043b", "https://cloud.tencent.com/document/product/236/41101",
        "TDE 加密功能开通后无法关闭", 1, None, None,
        dict(product="CDB", domain="加密与密钥",
             question="腾讯云云数据库 MySQL 实例开通 TDE 透明数据加密之后还能关闭吗？",
             answer="不能：TDE 加密功能开通后无法关闭，开启前需确认该实例确实需要静态数据加密。",
             conditions="实例需为 MySQL 5.7/8.0 的双节点、三节点等支持 TDE 的架构",
             cwa="可以随时关闭，与开启一样在控制台点一下开关即可",
             ctype="无", wao="常识推断", diff="中", stab="静态事实"),
    ),
    (
        "K-044", "K-044", "https://cloud.tencent.com/document/product/573/38399",
        "默认情况下，密钥轮换处于关闭状态", 1, None, None,
        dict(product="KMS", domain="加密与密钥",
             question="腾讯云 KMS 根密钥开启密钥轮换后，多久自动轮换一次？",
             answer="一年轮换一次；轮换默认处于关闭状态，需要手动启用。",
             conditions="仅对开启了轮换策略的根密钥（CMK）生效",
             cwa="默认已开启轮换，且每 90 天自动轮换一次",
             ctype="无", wao="他云做法", diff="易", stab="可变默认值"),
    ),
    (
        "K-045", "K-045", "https://cloud.tencent.com/document/product/436/40117",
        "目前存储桶支持的加密方式有", 3, None, None,
        dict(product="COS", domain="加密与密钥",
             question="腾讯云 COS 的存储桶加密配置支持哪几种加密方式？",
             answer="两种：SSE-COS（COS 托管密钥）与 SSE-KMS（KMS 托管密钥）。",
             conditions="指桶级“存储桶加密”配置；对象级服务端加密还可额外使用客户自供密钥的 SSE-C",
             cwa="桶级只支持 SSE-KMS 一种，SSE-COS 只能在上传对象时单独指定",
             ctype="无", wao="盲答", diff="中", stab="静态事实"),
    ),
    (
        "K-046", "K-046", "https://cloud.tencent.com/document/product/213/112626",
        "为了数据安全，安全组的入站规则", 1, "为了数据安全", "禁止外部网络的远程访问。",
        dict(product="安全组", domain="网络与端口",
             question="腾讯云新建安全组的入站规则默认策略是什么？",
             answer="拒绝：默认禁止外部网络访问，需要放通相应端口的入站规则才能被访问。",
             conditions="指安全组入站规则的默认策略，与创建时选用哪个模板无关",
             cwa="默认允许所有入站流量，创建后需自己加拒绝规则",
             ctype="无", wao="盲答", diff="易", stab="静态事实"),
    ),
    (
        "K-047", "T047b", "https://cloud.tencent.com/document/product/215/20089",
        "当有流量入/出绑定某安全组", 1, None, None,
        dict(product="安全组", domain="网络与端口",
             question="腾讯云安全组内的多条规则如何确定优先级？",
             answer="按规则列表位置从上到下依次匹配，列表顶端最先匹配，命中即执行且不再匹配后续规则。",
             conditions="实例绑定多个安全组时先按安全组优先级排序，再在各组内按列表位置匹配",
             cwa="按规则精确度（网段掩码越长越优先）匹配，或拒绝规则一律优先于允许规则",
             ctype="无", wao="他云做法", diff="中", stab="静态事实"),
    ),
    (
        "K-048", "K-046", "https://cloud.tencent.com/document/product/213/112626",
        "如果您选择自定义安全组规则", 1, "如果您选择自定义安全组规则", None,
        dict(product="安全组", domain="网络与端口",
             question="腾讯云创建云服务器时选择“自定义”安全组规则，新建安全组的出站规则默认是什么？",
             answer="全部拒绝，需要放通相应端口的出站规则才能访问外部网络资源。",
             conditions="控制台创建 CVM 时选“自定义”安全组；若选“放通全部端口”或“放通22，80，443，3389端口和 ICMP 协议”模板，出站为全部放通",
             cwa="出站默认允许所有流量，安全组只限制入站",
             ctype="事实互斥", wao="他云做法", diff="难", stab="可变默认值"),
    ),
    (
        "K-049", "K-049", "https://cloud.tencent.com/document/product/214/6097",
        "检测间隔", 4, None, None,
        dict(product="CLB", domain="网络与端口",
             question="腾讯云 CLB 健康检查的“检测间隔”默认是多少秒？",
             answer="5 秒，可配置范围为 2~300 秒，且必须大于响应超时时间。",
             conditions="指 CLB 监听器健康检查配置项（四层与七层共用同一套默认值）",
             cwa="默认 10 秒，这是多数负载均衡与监控探针的通用默认间隔",
             ctype="无", wao="常识推断", diff="中", stab="可变默认值"),
    ),
    (
        "K-050", "K-050", "https://cloud.tencent.com/document/product/215/43280",
        "默认安全组会放通所有IPv4规则", 1, None, None,
        dict(product="VPC安全组", domain="网络与端口",
             question="腾讯云默认安全组创建后的初始规则是什么？",
             answer="放通所有 IPv4 规则（出入站全通），创建后通常需要再调用接口收紧规则。",
             conditions="指 CreateDefaultSecurityGroup 接口创建/获取的默认安全组；项目下已存在默认安全组时直接返回已有组",
             cwa="默认拒绝所有入站、仅放通出站，与其他云默认安全组一致",
             ctype="事实互斥", wao="他云做法", diff="难", stab="静态事实"),
    ),
]


def main() -> int:
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for (rid, src, url, anchor, nlines, start, end, f) in SPEC:
        quote = pick(src, anchor, nlines, start, end)
        body = page_body(load(src))
        nq = norm(quote)
        assert 10 <= len(quote) <= 300, (rid, len(quote))
        assert "\ufeff" not in quote and "\n" not in quote, rid
        assert nq in norm(body), f"{rid} quote mismatch"
        r = rec(rid, "腾讯云", f["product"], f["domain"], f["question"], f["answer"],
                f["conditions"], url, quote, f["cwa"], f["ctype"], f["wao"], f["diff"], f["stab"])
        rows.append(r)
        # 落证据页，供 lint 校验
        with open(os.path.join(PG, rid + ".txt"), "w", encoding="utf-8") as fh:
            fh.write("URL: " + url + "\n\n" + body)
    with open(os.path.join(OUT, "tencent.jsonl"), "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("wrote", len(rows), "records ->", os.path.join(OUT, "tencent.jsonl"))
    for r in rows:
        print(r["id"], len(r["evidence_quote"]), r["evidence_quote"][:60])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
