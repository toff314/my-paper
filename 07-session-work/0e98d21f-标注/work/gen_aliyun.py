#!/usr/bin/env python3
"""生成 annotated/aliyun.jsonl（K-001 ~ K-025），并逐条校验 quote 是否为抓取正文的连续子串。"""
import glob
import json
import os
import re
import sys

W = os.path.dirname(os.path.abspath(__file__))
PAGES = os.path.join(W, "pages_aliyun")


def norm(s: str) -> str:
    s = s.replace("\u3000", " ").replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u00a0", " ")
    return re.sub(r"\s+", "", s)


def page(rid: str) -> str:
    return norm(open(os.path.join(PAGES, rid + ".txt"), encoding="utf-8").read())


R = []


def add(**kw):
    R.append(kw)


COMMON = {
    "vendor": "阿里云",
    "evidence_accessed_at": "2026-10-29",
    "annotator": "fabric",
    "reviewer": "无",
    "review_status": "linted",
    "pilot_error_rate": "无（待试点）",
    "conflict_type": "无",
    "conflict_with": "无",
}

add(
    id="K-001",
    product="RAM",
    security_domain="身份与权限",
    question="阿里云新建的 RAM 用户默认拥有哪些资源操作权限？",
    answer="没有任何操作权限，必须由阿里云账号或管理员 RAM 用户显式授权后才能操作资源",
    conditions="无",
    evidence_url="https://help.aliyun.com/zh/ram/policy-overview",
    evidence_quote="新建的 RAM 身份默认没有任何操作权限，只有在被授权之后，才能通过控制台和 API 操作资源。",
    common_wrong_answer="认为新建 RAM 用户自带只读权限，登录控制台即可查看账号内资源，无需额外授权",
    wrong_answer_origin="常识推断",
    difficulty="易",
    fact_stability="静态事实",
)
add(
    id="K-002",
    product="RAM",
    security_domain="身份与权限",
    question="阿里云账号（主账号）本身是否属于 RAM 用户？",
    answer="不属于，主账号是资源属主并拥有全部权限，RAM 用户是主账号在 RAM 中创建的独立身份",
    conditions="无",
    evidence_url="https://help.aliyun.com/zh/ram/product-overview/what-is-ram",
    evidence_quote="当您完成 步骤 1：注册阿里云账号 即可获得主账号。阿里云主账号类似于 Linux 系统中的 root 用户，权限极大，但不适合日常使用。主账号可以在 RAM 中创建 RAM 用户 ，用于日常管理。",
    common_wrong_answer="认为主账号就是拥有管理员权限的 RAM 用户，只是叫法不同，可在 RAM 用户列表里看到主账号",
    wrong_answer_origin="常识推断",
    difficulty="中",
    fact_stability="静态事实",
)
add(
    id="K-003",
    product="STS",
    security_domain="身份与权限",
    question="阿里云 RAM 角色的 MaxSessionDuration（最大会话时间）可设置的最大值是多少秒？",
    answer="43200 秒（12 小时），取值范围 3600~43200 秒，默认值 3600 秒",
    conditions="指 RAM 角色自身的 MaxSessionDuration 属性；AssumeRole 请求的 DurationSeconds 不得超过该值",
    evidence_url="https://help.aliyun.com/zh/ram/developer-reference/api-ram-2015-05-01-createrole",
    evidence_quote="RAM 角色最大会话时间。取值范围：3600 秒~43200 秒。默认值：3600 秒。",
    common_wrong_answer="认为 STS 临时凭证上限固定为 1 小时不可调整，或只记得 12 小时上限而不知道下限是 3600 秒",
    wrong_answer_origin="常识推断",
    difficulty="难",
    fact_stability="静态事实",
)
add(
    id="K-004",
    product="RAM",
    security_domain="身份与权限",
    question="阿里云 RAM 密码策略中密码有效期最大可设置为多少天？",
    answer="1095 天，官方建议设置为 90 天以内",
    conditions="无",
    evidence_url="https://help.aliyun.com/zh/ram/user-guide/configure-a-password-policy-for-ram-users",
    evidence_quote="密码的最长可用时间。单位：天。最大值：1095。",
    common_wrong_answer="按等保与常见云产品经验答 730 天（两年），把 730 当成上限",
    wrong_answer_origin="检查项",
    difficulty="中",
    fact_stability="静态事实",
)
add(
    id="K-005",
    product="RAM",
    security_domain="身份与权限",
    question="每个阿里云 RAM 用户最多可以创建几个 AccessKey？",
    answer="2 个",
    conditions="无",
    evidence_url="https://help.aliyun.com/zh/ram/developer-reference/api-ram-2015-05-01-createaccesskey",
    evidence_quote="每个 RAM 用户最多可以创建 2 个 AccessKey。",
    common_wrong_answer="认为 AccessKey 数量不限制，或最多可创建 5 个以便多系统轮换",
    wrong_answer_origin="常识推断",
    difficulty="易",
    fact_stability="静态事实",
)
add(
    id="K-006",
    product="OSS",
    security_domain="对象存储公共访问",
    question="阿里云 OSS Bucket 创建后的默认读写权限是什么？",
    answer="私有（private），只有 Bucket 拥有者或被授权用户可以读写，其他人无法访问",
    conditions="无",
    evidence_url="https://help.aliyun.com/zh/oss/user-guide/oss-bucket-acl",
    evidence_quote="private（默认值） 私有。只有 Bucket 拥有者或被授权用户可以对该 Bucket 内的文件进行读写操作，其他人无法访问。",
    common_wrong_answer="认为新建 Bucket 默认公共读（public-read），上传即可被匿名访问，方便对外发布文件",
    wrong_answer_origin="常识推断",
    difficulty="易",
    fact_stability="静态事实",
)
add(
    id="K-007",
    product="OSS",
    security_domain="对象存储公共访问",
    question="阿里云 OSS Bucket 开启阻止公共访问后，ACL 为 public-read 的 Bucket 内对象还能被匿名读取吗？",
    answer="不能，开启后 OSS 会忽略 Bucket ACL 与 Bucket Policy 中的公共访问权限，匿名读取被拒绝",
    conditions="Bucket 自身或其上层（OSS 全局）已开启阻止公共访问",
    evidence_url="https://help.aliyun.com/zh/oss/user-guide/block-public-access",
    evidence_quote="开启后，已有的公共访问权限会被忽略，且无法创建新的公共访问权限。",
    common_wrong_answer="认为 ACL 优先级高于阻止公共访问，public-read 仍能被匿名读，只是新建公共权限受限",
    wrong_answer_origin="盲答",
    difficulty="中",
    fact_stability="静态事实",
)
add(
    id="K-008",
    product="OSS",
    security_domain="对象存储公共访问",
    question="阿里云 OSS 的 OSS 全局与单个 Bucket 都开启了阻止公共访问且设置不一致时，以哪一级为准？",
    answer="以 OSS 全局为准，优先级为 OSS 全局高于单个 Bucket，再高于单个接入点和单个对象 FC 接入点",
    conditions="同一账号下多个维度都配置了阻止公共访问时",
    evidence_url="https://help.aliyun.com/zh/oss/user-guide/block-public-access",
    evidence_quote="OSS 支持在以下四个维度开启阻止公共访问，当不同维度的设置不一致时，遵循以下优先级：OSS全局 ＞ 单个Bucket > 单个接入点 > 单个对象FC接入点",
    common_wrong_answer="认为下层更具体、以 Bucket 级设置为准，只要关掉该 Bucket 的阻止公共访问就能恢复匿名读",
    wrong_answer_origin="常识推断",
    difficulty="中",
    fact_stability="静态事实",
)
add(
    id="K-009",
    product="OSS",
    security_domain="对象存储公共访问",
    question="通过阿里云 OSS 控制台创建新 Bucket 时，阻止公共访问功能的默认状态是什么？",
    answer="默认开启，此时 Bucket ACL 只能设置为 private",
    conditions="通过 OSS 控制台创建 Bucket 时",
    evidence_url="https://help.aliyun.com/zh/oss/user-guide/oss-bucket-acl",
    evidence_quote="创建 Bucket 时默认开启 阻止公共访问 ，Bucket ACL 只能设置为 private。如需设置为 public-read 或 public-read-write，请先关闭阻止公共访问。",
    common_wrong_answer="按旧版文档与他云经验认为阻止公共访问默认关闭，创建后可直接把 ACL 改成 public-read",
    wrong_answer_origin="检查项",
    difficulty="中",
    fact_stability="可变默认值",
    conflict_type="版本不同",
    conflict_with="阿里云旧版 OSS 文档：阻止公共访问需手动开启、默认关闭",
)
add(
    id="K-010",
    product="OSS",
    security_domain="对象存储公共访问",
    question="同一阿里云账号在同一地域内默认最多可创建多少个 OSS Bucket？",
    answer="100 个，超出后需通过配额中心申请提升",
    conditions="同一阿里云账号、同一地域，且未在配额中心提升配额",
    evidence_url="https://help.aliyun.com/zh/oss/user-guide/limits",
    evidence_quote="同一阿里云账号在同一地域内创建的存储空间总数不能超过 100 个。如果您的业务需要创建更多数量的存储空间，请通过 配额中心 提交申请。",
    common_wrong_answer="把 100 个当成整个账号的全局总量，忽略配额是按地域分别计算",
    wrong_answer_origin="检查项",
    difficulty="中",
    fact_stability="静态事实",
)
add(
    id="K-011",
    product="ActionTrail",
    security_domain="日志与审计",
    question="阿里云操作审计控制台默认可查询多少天内的历史事件？",
    answer="最近 90 天，更早的事件必须创建跟踪投递到日志服务 SLS 或 OSS 才能追溯",
    conditions="账号未创建跟踪把事件投递到 SLS 或 OSS 时",
    evidence_url="https://help.aliyun.com/zh/actiontrail/support/time-range-that-actiontrail-supports-to-query-historical-events",
    evidence_quote="操作审计仅默认为每个阿里云账号记录最近 90 天的历史事件，若需访问超出此范围的历史事件，您必须创建跟踪才能记录更长时间的事件。",
    common_wrong_answer="认为操作审计默认保存 180 天以满足等保 2.0 的六个月留存要求",
    wrong_answer_origin="检查项",
    difficulty="易",
    fact_stability="可变默认值",
)
add(
    id="K-012",
    product="OSS",
    security_domain="日志与审计",
    question="阿里云 OSS 日志转存功能开启期间，访问日志文件按什么周期生成？",
    answer="每隔 1 小时生成一个日志文件",
    conditions="日志转存功能处于开启状态",
    evidence_url="https://help.aliyun.com/zh/oss/user-guide/logging",
    evidence_quote="在您关闭日志转存功能前，OSS 的日志文件会每隔 1 小时生成一次。",
    common_wrong_answer="认为访问日志实时逐条写入目标 Bucket，或每天汇总生成一个日志文件",
    wrong_answer_origin="常识推断",
    difficulty="中",
    fact_stability="静态事实",
)
add(
    id="K-013",
    product="SLS",
    security_domain="日志与审计",
    question="阿里云日志服务 SLS 中新建 Logstore 的数据保存时间默认是多少天？",
    answer="30 天，可修改为 1~3650 天，3650 表示永久保存",
    conditions="新建 Logstore 时未修改数据保存时间",
    evidence_url="https://help.aliyun.com/zh/sls/user-guide/manage-a-logstore",
    evidence_quote="数据保存时间：默认为 30 天。",
    common_wrong_answer="按 CloudWatch Logs 经验答默认永久保存，或按 S3 生命周期习惯答 7 天",
    wrong_answer_origin="他云做法",
    difficulty="中",
    fact_stability="可变默认值",
)
add(
    id="K-014",
    product="VPC",
    security_domain="日志与审计",
    question="阿里云 VPC 默认是否记录网络流量日志？",
    answer="不记录，须手动开启 VPC 流日志功能后才会采集弹性网卡流量并投递到日志服务",
    conditions="未创建流日志实例时",
    evidence_url="https://help.aliyun.com/zh/vpc/vpc-flow-logs",
    evidence_quote="阿里云 VPC 默认不记录网络日志。若需满足等保要求， 开启 VPC 流日志功能 即可记录并分析出入弹性网卡的流量信息，实现安全合规监控。",
    common_wrong_answer="认为 VPC 自带网络访问日志并默认投递到日志服务，可直接在 SLS 中检索流量记录",
    wrong_answer_origin="他云做法",
    difficulty="易",
    fact_stability="静态事实",
)
add(
    id="K-015",
    product="RDS",
    security_domain="日志与审计",
    question="阿里云 RDS MySQL 实例默认是否记录数据库登录日志？",
    answer="默认不记录，只有主动开启 SQL 洞察和审计功能后系统才会记录登录事件",
    conditions="RDS MySQL 实例；开启前产生的登录记录不会保留，也无法补查",
    evidence_url="https://help.aliyun.com/zh/rds/apsaradb-rds-for-mysql/use-the-sql-explorer-and-audit-feature-on-an-apsaradb-rds-for-mysql-instance",
    evidence_quote="登录记录： RDS MySQL 默认不记录登录日志。只有主动开启 SQL 洞察和审计 功能后，系统才会记录登录事件",
    common_wrong_answer="认为 RDS 默认开启 SQL 审计，出事时可直接按 LOGIN 操作类型回溯谁登录过实例",
    wrong_answer_origin="检查项",
    difficulty="中",
    fact_stability="静态事实",
)
add(
    id="K-016",
    product="KMS",
    security_domain="加密与密钥",
    question="阿里云 KMS 用户主密钥计划删除后，最短等待期是多少天？",
    answer="7 天，计划删除周期可选 7~30 天，KMS 不提供直接删除",
    conditions="用户主密钥；默认密钥与服务密钥不支持删除",
    evidence_url="https://help.aliyun.com/zh/kms/key-management-service/delete-a-key",
    evidence_quote="对于主密钥的删除，KMS只提供计划删除密钥的方式（周期为7~30天），而不提供直接删除的方式",
    common_wrong_answer="认为密钥可以立即彻底删除、删除后立刻不可解密，没有强制等待窗口",
    wrong_answer_origin="常识推断",
    difficulty="中",
    fact_stability="静态事实",
)
add(
    id="K-017",
    product="KMS",
    security_domain="加密与密钥",
    question="阿里云 KMS 的默认密钥（含服务密钥与默认主密钥）是否收费？",
    answer="免费，由 KMS 免费提供，无需购买密钥管理实例",
    conditions="默认密钥仅用于云产品服务端加密",
    evidence_url="https://help.aliyun.com/zh/kms/key-management-service/product-overview/kms-billing",
    evidence_quote="阿里云 KMS 免费提供默认密钥用于云产品服务端加密，无需购买实例。",
    common_wrong_answer="认为 KMS 所有密钥都按密钥和密钥版本数量计费，默认密钥同样按月收费",
    wrong_answer_origin="检查项",
    difficulty="易",
    fact_stability="静态事实",
)
add(
    id="K-018",
    product="RDS",
    security_domain="加密与密钥",
    question="阿里云 RDS MySQL 实例开通 TDE 透明数据加密后，能否再关闭该加密功能？",
    answer="不能关闭，也无法修改密钥，开通时还会重启实例并显著增加 CPU 使用率",
    conditions="RDS MySQL 实例已开启 TDE",
    evidence_url="https://help.aliyun.com/zh/rds/apsaradb-rds-for-mysql/configure-tde-for-an-apsaradb-rds-for-mysql-instance",
    evidence_quote="TDE 开通后 无法关闭，无法修改密钥，会显著增加 CPU 使用率 。",
    common_wrong_answer="认为 TDE 与云盘加密一样可以按需开关，性能不达标时可随时关闭",
    wrong_answer_origin="他云做法",
    difficulty="中",
    fact_stability="静态事实",
)
add(
    id="K-019",
    product="OSS",
    security_domain="加密与密钥",
    question="阿里云 OSS 使用 SSE-KMS 加密时，加密密钥来自哪里？",
    answer="来自 KMS 托管的 CMK，可用 OSS 默认托管的 KMS 密钥或用户指定的 CMK ID",
    conditions="Bucket 或对象显式选择 SSE-KMS 加密方式时",
    evidence_url="https://help.aliyun.com/zh/oss/user-guide/data-encryption/",
    evidence_quote="上传文件时，可以使用默认 KMS（Key Management Service）托管的 CMK（Customer Master Key）或者指定的 CMK ID 进行加解密操作。",
    common_wrong_answer="认为 SSE-KMS 由 OSS 自己生成并托管密钥，与 KMS 服务和 CMK 权限体系无关",
    wrong_answer_origin="常识推断",
    difficulty="中",
    fact_stability="静态事实",
)
add(
    id="K-020",
    product="KMS",
    security_domain="加密与密钥",
    question="阿里云 KMS 默认密钥开启轮转后，轮转周期是多少天？",
    answer="365 天且不支持修改，用户自建密钥才可在 7~365 天内自定义周期",
    conditions="默认密钥（服务密钥与默认主密钥），且已购买默认密钥轮转增值服务",
    evidence_url="https://help.aliyun.com/zh/kms/key-management-service/user-guide/configure-key-rotation",
    evidence_quote="轮转周期为 365 天且不支持修改。开启轮转后，当密钥版本创建时间满 365 天后会首次轮转，以后每隔 365 天轮转一次。",
    common_wrong_answer="认为所有主密钥开启自动轮转后都可在 7~365 天之间自定义，默认周期统一为 90 天",
    wrong_answer_origin="常识推断",
    difficulty="中",
    fact_stability="静态事实",
)
add(
    id="K-021",
    product="ECS安全组",
    security_domain="网络与端口",
    question="阿里云普通安全组在默认的组内互通策略下，入方向的默认访问控制规则是什么？",
    answer="放行同安全组内其他 ECS 实例经内网访问的流量，其余未匹配自定义规则的流量一律拒绝",
    conditions="普通安全组且组内连通策略为默认的组内互通；企业级安全组入方向默认拒绝全部流量",
    evidence_url="https://help.aliyun.com/zh/ecs/user-guide/basic-security-groups-and-advanced-security-groups",
    evidence_quote="如下表所示，在普通安全组的组内连通策略为组内互通时，不论安全组自定义规则如何配置，同安全组内其他 ECS 实例通过内网访问的流量将被放行（序号 1）。",
    common_wrong_answer="认为新建安全组入方向默认放行全部流量，或至少默认放行 ICMP 与 22 端口",
    wrong_answer_origin="他云做法",
    difficulty="中",
    fact_stability="静态事实",
)
add(
    id="K-022",
    product="ECS安全组",
    security_domain="网络与端口",
    question="阿里云安全组规则的优先级数值如何决定生效顺序？",
    answer="数值越小优先级越高、越先被匹配，取值范围 1~100，同优先级时拒绝规则排在允许规则之前",
    conditions="无",
    evidence_url="https://help.aliyun.com/zh/ecs/user-guide/security-group-rules",
    evidence_quote="优先级 ：取值范围为 1~100，数值越小，代表优先级越高。安全组规则的排序，首先考虑优先级，其次考虑授权策略",
    common_wrong_answer="认为数值越大优先级越高（100 才最高），或以为安全组规则没有优先级、全部规则同时生效",
    wrong_answer_origin="常识推断",
    difficulty="易",
    fact_stability="静态事实",
)
add(
    id="K-023",
    product="ECS安全组",
    security_domain="网络与端口",
    question="阿里云 ECS 实例创建后，公网 22 端口默认是否对外开放？",
    answer="不开放，入方向默认拒绝所有流量，须手动添加入方向规则放行 22 端口",
    conditions="购买实例时未勾选控制台的 SSH（22）一键放行快捷配置",
    evidence_url="https://help.aliyun.com/zh/ecs/user-guide/start-using-security-groups",
    evidence_quote="默认拒绝： 默认拒绝所有入方向流量。仅在必要时，添加入方向规则，放行特定端口和来源的访问。",
    common_wrong_answer="认为新购实例会自动放开 22 端口方便远程登录，公网直接 ssh 即可连上",
    wrong_answer_origin="常识推断",
    difficulty="中",
    fact_stability="静态事实",
)
add(
    id="K-024",
    product="ECS安全组",
    security_domain="网络与端口",
    question="阿里云普通安全组的出方向默认访问控制规则是什么？",
    answer="未匹配自定义规则时允许放行全部出方向流量",
    conditions="普通安全组；企业级安全组出方向默认拒绝全部流量",
    evidence_url="https://help.aliyun.com/zh/ecs/user-guide/basic-security-groups-and-advanced-security-groups",
    evidence_quote="如下表所示，普通安全组出方向流量，如果与安全组出方向规则匹配，将按照规则指定的授权策略，允许或拒绝放行（序号 1）。否则，其他任何出方向流量，将会被允许放行（序号 2）。",
    common_wrong_answer="认为普通安全组出方向与入方向一样默认全部拒绝，必须逐条放行才能访问外网",
    wrong_answer_origin="盲答",
    difficulty="中",
    fact_stability="静态事实",
    conflict_type="条件不同",
    conflict_with="阿里云企业级安全组：出方向默认拒绝全部流量",
)
add(
    id="K-025",
    product="ECS安全组",
    security_domain="网络与端口",
    question="阿里云单张弹性网卡（ENI）最多可以关联多少个安全组？",
    answer="10 个，普通安全组与企业级安全组相同",
    conditions="无",
    evidence_url="https://help.aliyun.com/zh/ecs/user-guide/limitations",
    evidence_quote="单张弹性网卡可以关联的安全组数量 10 与普通安全组相同",
    common_wrong_answer="按 AWS 经验答 5 个（同一张网卡同一类型安全组上限为 5）",
    wrong_answer_origin="他云做法",
    difficulty="难",
    fact_stability="静态事实",
)


def main() -> int:
    for r in R:
        r.update({k: v for k, v in COMMON.items() if k not in r})
        for k, v in list(r.items()):
            if isinstance(v, str):
                r[k] = v.replace("\n", " ")
    bad = 0
    for r in R:
        p = page(r["id"])
        if norm(r["evidence_quote"]) not in p:
            bad += 1
            print("MISS", r["id"], r["evidence_url"])
    order = [
        "id", "vendor", "product", "security_domain", "question", "answer", "conditions",
        "evidence_url", "evidence_quote", "common_wrong_answer", "conflict_type",
        "evidence_accessed_at", "wrong_answer_origin", "difficulty", "fact_stability",
        "annotator", "reviewer", "review_status", "pilot_error_rate", "conflict_with",
    ]
    os.makedirs(os.path.join(W, "annotated"), exist_ok=True)
    with open(os.path.join(W, "annotated", "aliyun.jsonl"), "w", encoding="utf-8") as f:
        for r in R:
            f.write(json.dumps({k: r[k] for k in order}, ensure_ascii=False) + "\n")
    print(f"wrote {len(R)} records, quote miss {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
