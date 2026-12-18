#!/usr/bin/env python3
"""构建 annotated/aws.jsonl：每个 evidence_quote 都从抓取正文里按起止标记切出，
保证是 page 的逐字连续子串（norm 后子串成立）。"""
import json
import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))
AWS = "docs.aws.amazon.com"
DATE = "2026-10-29"


def load(name: str) -> str:
    with open(os.path.join(BASE, name), encoding="utf-8") as f:
        return f.read()


FILES = {}


def page(name: str) -> str:
    if name not in FILES:
        FILES[name] = load(name)
    return FILES[name]


def url_of(name: str) -> str:
    return page(name).splitlines()[0].replace("URL: ", "").strip()


def cut(name: str, start: str, end: str) -> str:
    text = re.sub(r"\s+", " ", page(name))
    i = text.find(start)
    assert i >= 0, f"{name}: start not found: {start!r}"
    j = text.find(end, i)
    assert j >= 0, f"{name}: end not found: {end!r}"
    raw = text[i : j + len(end)]
    return re.sub(r"\s+", " ", raw).strip()


def norm(s: str) -> str:
    s = s.replace("\u3000", " ").replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"').replace("\u00a0", " ")
    return re.sub(r"\s+", "", s)


R = []


def add(rid, product, domain, q, a, cond, fname, span, wrong, origin, diff, stab,
        conflict="无", conflict_with="无"):
    quote = cut(fname, span[0], span[1])
    assert norm(quote) in norm(page(fname)), f"{rid}: quote 不在正文"
    assert 10 <= len(quote) <= 300, f"{rid}: quote 长度 {len(quote)}"
    R.append({
        "id": rid,
        "vendor": "AWS",
        "product": product,
        "security_domain": domain,
        "question": q,
        "answer": a,
        "conditions": cond,
        "evidence_url": url_of(fname),
        "evidence_quote": quote,
        "common_wrong_answer": wrong,
        "conflict_type": conflict,
        "evidence_accessed_at": DATE,
        "wrong_answer_origin": origin,
        "difficulty": diff,
        "fact_stability": stab,
        "annotator": "fabric",
        "reviewer": "无",
        "review_status": "linted",
        "pilot_error_rate": "无（待试点）",
        "conflict_with": conflict_with,
    })


IAM_U = "pages_aws2/R03.txt"  # IAM User Guide - IAM users

add("K-076", "IAM", "身份与权限",
    "拥有 AdministratorAccess 等管理员权限的 AWS IAM 用户，与 AWS 账号根用户是同一个身份吗？",
    "不是同一个身份，IAM 用户与账号根用户是两个独立的身份实体，管理员 IAM 用户不等于根用户",
    "无",
    IAM_U,
    ("An IAM user with administrator permissions is not the same thing",
     "AWS account root user."),
    "认为给 IAM 用户挂上 AdministratorAccess 就等于拿到 root 用户身份，二者可互换使用",
    "常识推断", "中", "静态事实")

add("K-077", "IAM", "身份与权限",
    "在 AWS 中新建一个 IAM 用户后，该用户默认拥有哪些 AWS 操作权限？",
    "没有任何权限，不能执行任何 AWS 操作、也不能访问任何 AWS 资源",
    "无",
    IAM_U,
    ("By default, a new IAM user has no permissions to do",
     "access any AWS resources."),
    "认为新建 IAM 用户自带只读权限（如 IAMReadOnlyAccess 或默认读权限），可直接查看控制台资源",
    "他云做法", "易", "静态事实")

add("K-078", "IAM", "身份与权限",
    "AWS 账号的 IAM 密码策略是否约束 AWS 账号根用户（root）的密码？",
    "不约束，IAM 密码策略只作用于 IAM 用户密码，不适用于根用户密码和 IAM 用户访问密钥",
    "无",
    "pages_aws/K-078.txt",
    ("The IAM password policy does not apply",
     "IAM user access keys."),
    "认为账号级密码策略（长度、复杂度、有效期）会一并约束 root 用户密码",
    "常识推断", "中", "静态事实")

add("K-079", "STS", "身份与权限",
    "调用 AWS STS AssumeRole 时，DurationSeconds 参数可设置的最大值是多少秒？",
    "43200 秒（12 小时），默认值为 3600 秒，最小值 900 秒",
    "角色最大会话时长（maximum session duration）必须设为 12 小时；角色链（role chaining）场景下超过 1 小时会失败",
    "pages_aws/K-079.txt",
    ("You can specify a parameter value of up to 43200 seconds",
     "maximum session duration setting for your role."),
    "套用阿里云 STS 的 3600 秒或腾讯云 7200 秒上限，或把 AWS 默认值 3600 秒当成上限",
    "他云做法", "中", "静态事实")

add("K-080", "IAM", "身份与权限",
    "每个 AWS IAM 用户最多可以同时拥有几个访问密钥（access key）？",
    "最多 2 个访问密钥，每个访问密钥由访问密钥 ID 和私有访问密钥成对组成",
    "无",
    "pages_aws/K-080.txt",
    ("You can have a maximum of two access keys per user.",
     "You can have a maximum of two access keys per user."),
    "按“长期密钥可以随便建多个”的习惯推断，错答 5 个或不限数量，忽略了 AWS 每个 IAM 用户的上限",
    "常识推断", "易", "静态事实")

add("K-081", "S3", "对象存储公共访问",
    "新建的 AWS S3 通用存储桶默认采用哪一项 Object Ownership（对象所有权）设置？",
    "Bucket owner enforced，即 ACL 被禁用、桶所有者自动拥有桶内全部对象并完全控制",
    "只对新建桶默认成立；既有桶需手动启用或保持原设置",
    "pages_aws/K-081.txt",
    ("By default, Object Ownership is set to the Bucket",
     "all ACLs are disabled."),
    "沿用旧习惯认为新建桶默认 Object writer 或 Bucket owner preferred，ACL 默认启用",
    "常识推断", "中", "可变默认值")

add("K-082", "S3", "对象存储公共访问",
    "新建的 AWS S3 桶、访问点和对象，默认是否允许公共访问？",
    "不允许，新建桶、访问点和对象默认都不开放公共访问",
    "仍可通过桶策略、访问点策略或对象权限显式放开公共访问",
    "pages_aws/K-082.txt",
    ("By default, new buckets, access points,",
     "don't allow public access."),
    "认为新建桶默认就是公共可读的静态网站桶，或认为默认四项 Block Public Access 全开即等于桶策略被锁死",
    "他云做法", "中", "可变默认值")

add("K-083", "S3", "对象存储公共访问",
    "自 2023 年 1 月 5 日起，上传到 AWS S3 且请求头未指定加密的对象默认使用哪种服务端加密？",
    "SSE-S3，即使用 Amazon S3 托管密钥的服务端加密",
    "未在 PUT 请求头中指定加密信息；该默认加密不额外收费",
    "pages_aws/K-083.txt",
    ("Amazon S3 buckets have bucket encryption enabled by default",
     "managed keys (SSE-S3)."),
    "套用阿里云 OSS 默认不加密、腾讯云 COS 需手动开启，或以为是 SSE-KMS",
    "他云做法", "中", "可变默认值")

add("K-084", "S3", "对象存储公共访问",
    "AWS 通用存储桶（general purpose bucket）名称的长度范围与允许字符集是什么？",
    "长度 3 到 63 个字符，只能用小写字母、数字、句点（.）和连字符（-）",
    "适用于通用存储桶；名称还须以字母或数字开头结尾，且不得包含相邻的两个句点",
    "pages_aws/K-084.txt",
    ("Bucket names must be between 3 (min)",
     "hyphens ( - )."),
    "套用阿里云 Bucket 3-63 位但允许大写字母与下划线，或以为 AWS 也允许大写和下划线",
    "他云做法", "易", "静态事实")

add("K-085", "S3", "对象存储公共访问",
    "在启用 ACL 的 S3 存储桶上创建桶或对象时，Amazon S3 自动生成的默认 ACL 授予什么权限？",
    "默认 ACL 只包含一条 Grant：授予资源所有者（owner）FULL_CONTROL",
    "仅当桶未被设为 Bucket owner enforced（即 ACL 处于启用状态）时才有实际意义",
    "pages_aws/K-085.txt",
    ("When you create a bucket or an object, Amazon S3 creates a default ACL",
     "full control over the resource."),
    "误认为默认 ACL 是 public-read 或 private 之外会顺带授予桶所有者 READ，甚至认为默认允许同账号任意访问",
    "检查项", "中", "静态事实")

add("K-086", "CloudTrail", "日志与审计",
    "AWS CloudTrail 的 Event history（事件历史）默认可以在线查询过去多少天的事件？",
    "90 天，且只包含管理事件（management events）",
    "未额外创建跟踪（trail）或事件数据存储；查询按单个 Region、单个账号进行",
    "pages_aws/K-086.txt",
    ("The event history provides a viewable",
     "management events in an AWS Region."),
    "套用阿里云 ActionTrail 默认投递 OSS 长期保存，或误以为 CloudTrail 默认永久保存全部事件",
    "他云做法", "易", "静态事实")

add("K-087", "CloudTrail", "日志与审计",
    "新建 AWS CloudTrail 跟踪（trail）时，默认会记录哪一类事件？",
    "默认只记录管理事件（management events），不记录数据事件和 Insights 事件",
    "使用默认事件选择器，未显式添加数据事件或网络活动事件",
    "pages_aws2/R10.txt",
    ("By default, trails and event data stores log management events",
     "not data or Insights events."),
    "认为创建跟踪即默认记录 S3 对象级和数据层面操作，忽略了数据事件要单独开启且另行计费",
    "常识推断", "中", "可变默认值")

add("K-088", "S3", "日志与审计",
    "Amazon S3 服务器访问日志（server access logging）在新建桶上默认是否启用？",
    "默认不启用，S3 默认不收集服务器访问日志",
    "需通过 PutBucketLogging 或控制台显式开启，并指定目标存储桶或 CloudWatch Logs",
    "pages_aws2/R06.txt",
    ("By default, Amazon S3 doesn't collect server access logs.",
     "By default, Amazon S3 doesn't collect server access logs."),
    "按控制台“日志记录”页签以为建桶即默认开启访问日志，或与 CloudTrail 数据事件混淆",
    "常识推断", "易", "静态事实")

add("K-089", "VPC", "日志与审计",
    "用 AWS CLI 创建 VPC Flow Log 且未指定 --max-aggregation-interval 时，默认的最大聚合间隔是多少秒？",
    "600 秒（10 分钟），另一个可选值为 60 秒",
    "网络接口挂在 Nitro 实例上时实际聚合间隔恒为 60 秒或更短",
    "pages_aws6/R40.txt",
    ("When a network interface is attached to a Nitro-based instance",
     "Default: 600"),
    "以为 Flow Logs 聚合间隔默认 60 秒，或以为开启 Flow Logs 需要额外部署采集代理并影响转发性能",
    "盲答", "中", "可变默认值")

add("K-090", "CloudTrail", "日志与审计",
    "创建 CloudTrail 跟踪时若未显式设置 EnableLogFileValidation，日志文件完整性校验的默认值是什么？",
    "默认 false，即不启用日志文件完整性校验（不生成摘要文件）",
    "只影响该跟踪后续交付的日志文件；关闭期间摘要文件链会断裂",
    "pages_aws2/R09.txt",
    ("Specifies whether log file integrity validation is enabled.",
     "The default is false."),
    "认为 CloudTrail 会默认对被篡改的日志文件报警，因而误答为默认开启（签名与摘要默认生成）",
    "常识推断", "中", "可变默认值")

add("K-091", "KMS", "加密与密钥",
    "对 AWS KMS 客户托管密钥执行计划删除（schedule key deletion）时，默认的等待期是多少天？",
    "30 天，可设置的等待期范围为 7 到 30 天",
    "仅客户托管密钥可计划删除；AWS 托管密钥和 AWS 自有密钥不能删除",
    "pages_aws/K-091.txt",
    ("AWS KMS requires you to set a waiting period of 7",
     "The default waiting period is 30 days."),
    "套用华为云 KMS 计划删除 7-1096 天或阿里云密钥 7-30 天但把默认值说成 7 天",
    "他云做法", "中", "可变默认值")

add("K-092", "KMS", "加密与密钥",
    "AWS 托管密钥（如 aws/s3、aws/ebs）是否收取月度密钥存在费？",
    "不收取月费（没有 monthly fee），但每次使用该密钥的 API 调用会按所用 AWS 服务计费",
    "仅指 AWS managed key；客户托管密钥按密钥按月计费并另计调用费",
    "pages_aws/K-092.txt",
    ("You don't have to create or maintain the key",
     "monthly fee for an AWS managed key."),
    "把 KMS 的密钥月费（约 1 美元/密钥/月）套到所有 KMS 密钥上，误答 aws/s3 等托管密钥也收月费",
    "检查项", "中", "静态事实")

add("K-093", "KMS", "加密与密钥",
    "启用 AWS KMS 自动密钥轮转但未指定 RotationPeriodInDays 时，默认的轮转周期是多少天？",
    "365 天，即每年自动轮转一次密钥材料",
    "自动轮转需先对客户托管密钥手动启用；AWS 托管密钥由服务自行每年轮转",
    "pages_aws/K-093.txt",
    ("If you do not specify a value for RotationPeriodInDays",
     "the default value is 365 days."),
    "套用阿里云 KMS 默认 365 天但把周期说成 90 天，或以为 AWS 自动轮转默认开启且周期 30 天",
    "他云做法", "中", "可变默认值")

add("K-094", "EBS", "加密与密钥",
    "Amazon EBS 的“默认加密”（encryption by default）设置按什么范围生效？",
    "按 Region 生效：在某 Region 开启后，该 Region 内不能对单个卷或快照单独关闭加密",
    "仅影响该 Region 内新建的 EBS 卷与快照副本，对已有卷和快照无效",
    "pages_aws/K-094.txt",
    ("Encryption by default is a Region-specific setting.",
     "individual volumes or snapshots in that Region."),
    "把控制台里的全局开关当成账号级设置，误答“账号级一次开启即全 Region 生效”",
    "常识推断", "中", "静态事实")

add("K-095", "RDS", "加密与密钥",
    "通过 CreateDBInstance 创建 Amazon RDS 实例时，StorageEncrypted 参数的默认取值是什么？",
    "默认 false，即创建的 DB 实例存储不加密，需显式置为 true 才启用加密",
    "Aurora 实例不适用该参数，其加密由 DB 集群管理",
    "pages_aws2/R11.txt",
    ("Specifes whether the DB instance is encrypted.",
     "isn't encrypted."),
    "以为 RDS 与 S3 一样默认加密，或以为开启账号级 EBS 默认加密会连带 RDS 默认加密",
    "常识推断", "中", "可变默认值")

add("K-096", "VPC安全组", "网络与端口",
    "AWS VPC 默认安全组（default security group）自带的入站规则允许来自哪里的流量？",
    "只允许源为该默认安全组自身（规则源写的是本安全组 ID）的全部协议全部端口流量",
    "指 VPC 自带、名称为 default 的安全组；其规则可被修改，但不能删除该安全组",
    "pages_aws/K-096.txt",
    ("Allows inbound traffic from all resources",
     "ID of this security group."),
    "照搬阿里云默认安全组入方向放通 0.0.0.0/0 的 22/3389，或误答“默认安全组入站没有任何规则”",
    "他云做法", "难", "静态事实")

add("K-097", "VPC安全组", "网络与端口",
    "在 AWS 中新建一个自定义（非默认）安全组后，该安全组的入站规则处于什么状态？",
    "没有任何入站规则，因此在添加入站规则之前不允许任何入站流量",
    "出站侧另有一条允许全部出站流量的默认规则",
    "pages_aws/K-097.txt",
    ("When you first create a security group, it has no inbound rules.",
     "add inbound rules to the security group."),
    "套用阿里云新建安全组需先选模板（放通 22/3389）、腾讯云默认放通内网，误答新建即自带放通规则",
    "他云做法", "易", "静态事实")

add("K-098", "VPC", "网络与端口",
    "AWS 安全组与网络 ACL 在“返回流量”处理上的区别是什么？",
    "安全组有状态，返回流量自动放行；网络 ACL 无状态，返回流量必须显式加规则放行",
    "安全组作用于实例/ENI 层级且只有 allow 规则，网络 ACL 作用于子网层级且支持 allow 与 deny",
    "pages_aws/K-098.txt",
    ("When necessary, use",
     "perform stateful packet filtering"),
    "把安全组当无状态防火墙，于是为出站返回流量另行加放通规则；或以为网络 ACL 也会跟踪连接",
    "盲答", "中", "静态事实")

add("K-099", "VPC", "网络与端口",
    "AWS VPC 自带默认网络 ACL 的初始规则允许什么流量？",
    "入站和出站都允许全部流量通过关联子网",
    "IPv6 的放通规则仅在该 VPC 关联了 IPv6 CIDR 块时才会添加",
    "pages_aws/K-099.txt",
    ("A default network ACL is configured to allow all traffic",
     "associated."),
    "按安全组“默认拒绝、按需放通”的思路误答默认网络 ACL 全部拒绝，或以为默认 ACL 只放通内网",
    "常识推断", "中", "静态事实")

add("K-100", "VPC", "网络与端口",
    "AWS 网络 ACL 评估入站/出站流量时，如何决定使用哪一条规则？",
    "从规则号最小的规则开始依次评估，流量一旦匹配某条规则就立即生效并停止评估后续规则",
    "规则号取值范围 1 到 32766，末尾的星号规则用于兜底拒绝",
    "pages_aws/K-100.txt",
    ("We evaluate the rules in order, starting with the lowest numbered rule",
     "do not evaluate any additional rules."),
    "套用“deny 优先”或“按规则创建先后顺序”的防火墙习惯，误答先看拒绝规则或最后一条规则生效",
    "检查项", "中", "静态事实")

os.makedirs(os.path.join(BASE, "annotated"), exist_ok=True)
out = os.path.join(BASE, "annotated", "aws.jsonl")
with open(out, "w", encoding="utf-8") as f:
    for r in R:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("wrote", out, len(R))
for r in R:
    print(r["id"], len(r["evidence_quote"]), "|", r["evidence_quote"][:80], "...")
