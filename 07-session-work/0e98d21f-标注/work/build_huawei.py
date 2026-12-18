#!/usr/bin/env python3
"""生成 annotated/huawei.jsonl（华为云 K-051~K-075）。"""
import json
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "annotated", "huawei.jsonl")

R = []


def add(**kw):
    base = {
        "vendor": "华为云",
        "conflict_with": "无",
        "annotator": "fabric",
        "reviewer": "无",
        "review_status": "linted",
        "pilot_error_rate": "无（待试点）",
        "evidence_accessed_at": "2026-10-29",
    }
    base.update(kw)
    R.append(base)


add(
    id="K-051",
    product="IAM",
    security_domain="身份与权限",
    question="华为云主账号（域拥有者）是否属于 IAM 用户？",
    answer="不属于；主账号与 IAM 用户是父子关系，IAM 用户由账号在 IAM 中创建，只能拥有账号授予的资源使用权限。",
    conditions="无",
    evidence_url="https://support.huaweicloud.com/productdesc-iam/iam_01_0023.html",
    evidence_quote="账号与IAM用户可以类比为父子关系，账号是资源归属以及计费的主体，对其拥有的资源具有所有权限。IAM用户由账号创建，只能拥有账号授予的资源使用权限",
    common_wrong_answer="属于，主账号就是拥有全部权限的最高级 IAM 用户，只是不能删除自己。",
    conflict_type="无",
    wrong_answer_origin="常识推断",
    difficulty="易",
    fact_stability="静态事实",
)

add(
    id="K-052",
    product="IAM",
    security_domain="身份与权限",
    question="华为云新建 IAM 用户默认拥有什么权限？",
    answer="默认没有任何权限，需管理员授予策略或加入已授权的用户组后才能使用云服务资源。",
    conditions="无",
    evidence_url="https://support.huaweicloud.com/usermanual-iam/iam_02_0001.html",
    evidence_quote="默认情况下，新创建的IAM用户没有任何权限。管理员可以为其授予权限，或将其加入用户组",
    common_wrong_answer="默认拥有本账号下所有云服务的只读查看权限，便于新建用户先看再改。",
    conflict_type="无",
    wrong_answer_origin="常识推断",
    difficulty="易",
    fact_stability="静态事实",
)

add(
    id="K-053",
    product="IAM",
    security_domain="身份与权限",
    question="华为云临时安全凭证（临时 AK/SK 和 SecurityToken）的有效期最长是多少小时？",
    answer="最长 24 小时，可在 15 分钟至 24 小时之间设置。",
    conditions="指 IAM 临时安全凭证；永久访问密钥的有效期为永久。",
    evidence_url="https://support.huaweicloud.com/iam_faq/iam_01_0620.html",
    evidence_quote="临时安全凭证存在有效期，可以在15分钟至24小时之间进行设置；永久安全凭证的有效期为永久，并且不能进行设置。",
    common_wrong_answer="最长 12 小时（默认 1 小时、最长 12 小时，超时需重新调用 AssumeRole）。",
    conflict_type="事实互斥",
    wrong_answer_origin="他云做法",
    difficulty="中",
    fact_stability="静态事实",
)

add(
    id="K-054",
    product="IAM",
    security_domain="身份与权限",
    question="华为云每个 IAM 用户最多可创建几组永久访问密钥？",
    answer="2 个，且不支持通过配额提升扩容。",
    conditions="永久访问密钥（AK/SK）；临时安全凭证没有数量限制。",
    evidence_url="https://support.huaweicloud.com/iam_faq/iam_01_0617.html",
    evidence_quote="每个用户最多可创建 2 个访问密钥，不支持增加配额。",
    common_wrong_answer="默认 2 个，但可以提交工单把配额提升到 5 个。",
    conflict_type="无",
    wrong_answer_origin="常识推断",
    difficulty="易",
    fact_stability="静态事实",
)

add(
    id="K-055",
    product="IAM",
    security_domain="身份与权限",
    question="华为云主账号（账号）的访问密钥在哪里管理，与 IAM 用户的密钥是什么关系？",
    answer="在「我的凭证」页面自行管理；账号与 IAM 用户的访问密钥是单独的两套身份凭证，账号的密钥不出现在 IAM 用户的密钥管理中。",
    conditions="需要能登录控制台；IAM 用户的密钥由管理员在 IAM「安全设置」中管理。",
    evidence_url="https://support.huaweicloud.com/usermanual-iam/iam_02_0003.html",
    evidence_quote="在我的凭证中也可以 管理访问密钥 ，我的凭证适用于所有用户在可以登录控制台的情况下，自行管理访问密钥。账号和IAM用户的访问密钥是单独的身份凭证，即账号和IAM用户仅能使用自己的访问密钥进行API调用。",
    common_wrong_answer="在 IAM 控制台的「用户 > 安全设置」里统一管理，主账号密钥也会出现在该列表中。",
    conflict_type="无",
    wrong_answer_origin="他云做法",
    difficulty="中",
    fact_stability="控制台路径",
)

add(
    id="K-056",
    product="OBS",
    security_domain="对象存储公共访问",
    question="华为云 OBS 桶创建后的默认 ACL 是哪一种预定义权限？",
    answer="默认是预定义 ACL private（私有），只有桶拥有者拥有完全控制权限，其他任何人没有访问权限。",
    conditions="系统默认配置，未手工修改过桶 ACL。",
    evidence_url="https://support.huaweicloud.com/perms-cfg-obs/obs_40_0005.html",
    evidence_quote="桶或对象的所有者拥有完全控制的权限，其他任何人都没有访问权限。 系统默认配置为private。",
    common_wrong_answer="默认 public-read，桶创建后所有人即可读取桶内对象，需要再手动改成私有。",
    conflict_type="无",
    wrong_answer_origin="常识推断",
    difficulty="易",
    fact_stability="静态事实",
)

add(
    id="K-057",
    product="OBS",
    security_domain="对象存储公共访问",
    question="华为云 OBS 桶默认是否开启服务端加密？",
    answer="不开启，桶未开启加密时上传的对象不强制加密，需在桶或对象上单独配置加密。",
    conditions="桶级加密配置可随时开启，开启后仅对之后上传的对象生效。",
    evidence_url="https://support.huaweicloud.com/usermanual-obs/obs_03_0088.html",
    evidence_quote="桶未开启加密时，对象不强制加密，可以单独配置加密。",
    common_wrong_answer="默认开启服务端加密，桶内对象一律以密文存储，无需用户配置。",
    conflict_type="无",
    wrong_answer_origin="他云做法",
    difficulty="中",
    fact_stability="静态事实",
)

add(
    id="K-058",
    product="OBS",
    security_domain="对象存储公共访问",
    question="华为云 OBS 桶名的长度与字符规则是什么？",
    answer="长度 3 到 63 个字符，仅小写字母、数字、中划线、英文句号，且不能以中划线或句号开头及结尾。",
    conditions="桶名需全局唯一，遵循 DNS 命名规范。",
    evidence_url="https://support.huaweicloud.com/usermanual-obs/zh-cn_topic_0045829088.html",
    evidence_quote="长度范围为3到63个字符。 仅支持小写字母、数字、中划线（-）、英文句号（.），且不能以中划线（-）或英文句号（.）开头及结尾。",
    common_wrong_answer="长度 1 到 63 个字符，允许大写字母，系统会自动转成小写。",
    conflict_type="无",
    wrong_answer_origin="常识推断",
    difficulty="易",
    fact_stability="静态事实",
)

add(
    id="K-059",
    product="OBS",
    security_domain="对象存储公共访问",
    question="华为云 OBS 桶访问域名的结构是什么？",
    answer="结构为 BucketName.Endpoint，即桶名加上桶所在区域的终端节点，例如 bucketname.obs.cn-north-4.myhuaweicloud.com。",
    conditions="Endpoint 已包含 obs. 前缀，写作 obs.<region>.myhuaweicloud.com。",
    evidence_url="https://support.huaweicloud.com/productdesc-obs/obs_03_0152.html",
    evidence_quote="OBS 桶访问域名的结构为： BucketName.Endpoint 。其中 BucketName 为桶名称， Endpoint 为桶所在区域的终端节点（区域域名）。",
    common_wrong_answer="结构为 <bucketname>.obs.<region>.myhuaweicloud.com，即桶名后必须再拼一次 obs 和 region 两段。",
    conflict_type="无",
    wrong_answer_origin="常识推断",
    difficulty="中",
    fact_stability="静态事实",
)

add(
    id="K-060",
    product="OBS",
    security_domain="对象存储公共访问",
    question="华为云 OBS 中桶策略与 IAM 策略都是 Default Deny 时，仅把 ACL 设为 Allow 能让访问生效吗？",
    answer="不能，最终作用结果仍为 Deny；ACL 只是对桶策略的补充，无法把 Default Deny 翻转成 Allow。",
    conditions="指同账号下的 IAM 用户访问 OBS 桶内资源的判定。",
    evidence_url="https://support.huaweicloud.com/perms-cfg-obs/obs_40_0001.html",
    evidence_quote="当桶策略和IAM策略均为Default Deny，ACL设置为Allow时，由于ACL权限范围限制，最终的作用结果其实为Deny。ACL可以理解为对桶策略的一种补充。",
    common_wrong_answer="能，ACL 与桶策略是「任一允许即放行」，ACL 的 Allow 可以覆盖策略的默认拒绝。",
    conflict_type="无",
    wrong_answer_origin="常识推断",
    difficulty="难",
    fact_stability="静态事实",
)

add(
    id="K-061",
    product="CTS",
    security_domain="日志与审计",
    question="华为云云审计服务 CTS 默认是否已开通？",
    answer="默认未开通；首次使用需在追踪器页面手动单击「开通云审计服务」，系统随后自动创建一个名为 system 的管理追踪器。",
    conditions="无",
    evidence_url="https://support.huaweicloud.com/usermanual-cts/cts_02_0004.html",
    evidence_quote="用户首次进入云审计服务时，在追踪器页面单击“开通云审计服务”，系统会自动为您创建一个名为system的管理追踪器",
    common_wrong_answer="默认开启，控制台自动记录并免费保留 7 天操作事件，无需任何开通动作。",
    conflict_type="无",
    wrong_answer_origin="检查项",
    difficulty="中",
    fact_stability="控制台路径",
)

add(
    id="K-062",
    product="OBS",
    security_domain="日志与审计",
    question="华为云 OBS 桶的日志记录（访问日志）默认是否开启？",
    answer="默认不开启，OBS 默认不为桶收集访问日志，需手动为桶开启日志存储功能。",
    conditions="无",
    evidence_url="https://support.huaweicloud.com/usermanual-obs/zh-cn_topic_0045829095.html",
    evidence_quote="默认情况下，OBS不会为您的桶收集访问日志。",
    common_wrong_answer="默认开启，桶的访问日志会自动写入同区域的日志桶中。",
    conflict_type="无",
    wrong_answer_origin="常识推断",
    difficulty="易",
    fact_stability="静态事实",
)

add(
    id="K-063",
    product="LTS",
    security_domain="日志与审计",
    question="华为云 LTS 日志流的日志数据默认存储多少天？",
    answer="默认存储 30 天，可在 1 到 365 天之间设置。",
    conditions="无",
    evidence_url="https://support.huaweicloud.com/usermanual-lts/lts_04_0004.html",
    evidence_quote="日志数据默认存储30天，可以在1~365天之间设置。",
    common_wrong_answer="默认存储 7 天，最长只能保留 30 天。",
    conflict_type="无",
    wrong_answer_origin="常识推断",
    difficulty="易",
    fact_stability="静态事实",
)

add(
    id="K-064",
    product="VPC",
    security_domain="日志与审计",
    question="华为云 VPC 流日志功能本身是否收费？",
    answer="免费，流日志本身不收取费用，只需为使用过程中用到的其他云资源（如日志存到 LTS）付费。",
    conditions="无",
    evidence_url="https://support.huaweicloud.com/usermanual-vpc/FlowLog_0002.html",
    evidence_quote="VPC流日志本身是免费的，您只需要为使用过程中用到的其他云资源付费。",
    common_wrong_answer="按采集流量计费，每 GB 流量单独收取流日志费用。",
    conflict_type="无",
    wrong_answer_origin="他云做法",
    difficulty="中",
    fact_stability="静态事实",
)

add(
    id="K-065",
    product="RDS",
    security_domain="日志与审计",
    question="华为云 RDS for MySQL 的 SQL 审计日志默认是否开启？",
    answer="默认关闭，需手动开启；开启后会把所有 SQL 操作写入日志文件并增加数据库负载。",
    conditions="仅 RDS for MySQL 引擎；SQL Server 等引擎的审计日志默认行为不同。",
    evidence_url="https://support.huaweicloud.com/usermanual-rds-mysql/rds_sql_auditing_log.html",
    evidence_quote="RDS for MySQL默认关闭SQL审计功能，打开会增加数据库负载",
    common_wrong_answer="默认开启，所有 SQL 语句自动记入审计日志，关闭才需要额外操作。",
    conflict_type="条件不同",
    wrong_answer_origin="常识推断",
    difficulty="中",
    fact_stability="静态事实",
)

add(
    id="K-066",
    product="KMS",
    security_domain="加密与密钥",
    question="华为云 KMS 计划删除密钥（DeleteKey）的 pending_days 取值范围是多少天？",
    answer="7 到 1096 天，取整数，单位为天。",
    conditions="无",
    evidence_url="https://support.huaweicloud.com/api-dew/DeleteKey.html",
    evidence_quote="功能介绍：计划多少天后删除密钥，可设置7天～1096天内删除密钥。",
    common_wrong_answer="固定为 7 天等待期，不支持自定义删除时间。",
    conflict_type="无",
    wrong_answer_origin="常识推断",
    difficulty="中",
    fact_stability="静态事实",
)

add(
    id="K-067",
    product="KMS",
    security_domain="加密与密钥",
    question="华为云 KMS 的默认密钥（default key）是否收费？",
    answer="收费但只按「密钥请求 API 次数×API 请求费用」计费，不收密钥实例（存储）费用，与自定义密钥的计费公式不同。",
    conditions="默认密钥是 OBS 等云服务自动创建的用户主密钥，别名后缀为 /default。",
    evidence_url="https://support.huaweicloud.com/price-dew/dew_03_0006.html",
    evidence_quote="自定义密钥是用户自行通过KMS创建或导入的密钥。 按需计费 密钥实例费用 * 时长+密钥请求API次数 * API请求费用 默认密钥 默认密钥是对象存储服务（Object Storage Service，OBS）等其他云服务自动通过密钥管理为用户创建的用户主密钥，其别名后缀为“/default”。 按需计费 密钥请求API次数 * API请求费用",
    common_wrong_answer="默认密钥完全免费，因为它是云服务自动创建并托管的，不产生任何费用。",
    conflict_type="无",
    wrong_answer_origin="常识推断",
    difficulty="难",
    fact_stability="静态事实",
)

add(
    id="K-068",
    product="RDS",
    security_domain="加密与密钥",
    question="华为云 RDS for MySQL 的 TDE 加密开启后能否关闭？",
    answer="不能，TDE 加密功能一旦开启就不允许关闭。",
    conditions="指实例级 TDE 加密，开启前需先创建委托并授权。",
    evidence_url="https://support.huaweicloud.com/usermanual-rds-mysql/rds_05_0031.html",
    evidence_quote="TDE加密功能一旦开启，将不允许关闭，请您谨慎操作。",
    common_wrong_answer="可以随时关闭并解密表数据，TDE 只是一个可开关的加密选项。",
    conflict_type="无",
    wrong_answer_origin="常识推断",
    difficulty="难",
    fact_stability="静态事实",
)

add(
    id="K-069",
    product="OBS",
    security_domain="加密与密钥",
    question="华为云 OBS 支持哪几种服务端加密方式？",
    answer="三种：SSE-KMS、SSE-OBS、SSE-C，其中桶级加密仅支持 SSE-KMS 与 SSE-OBS。",
    conditions="SSE-C 仅支持对象级加密；SSE-KMS 的 SM4 算法仅部分区域支持。",
    evidence_url="https://support.huaweicloud.com/usermanual-obs/obs_03_0088.html",
    evidence_quote="OBS支持SSE-KMS、SSE-OBS、SSE-C三种加密方式：",
    common_wrong_answer="只有 SSE-KMS 一种（密钥必须由 KMS 托管），不提供 OBS 自托管密钥或用户自带密钥的方式。",
    conflict_type="无",
    wrong_answer_origin="常识推断",
    difficulty="中",
    fact_stability="静态事实",
)

add(
    id="K-070",
    product="KMS",
    security_domain="加密与密钥",
    question="华为云 KMS 自定义密钥开启密钥轮换后，默认的轮换周期是多少天？",
    answer="默认 365 天，轮换周期可设置为 30 到 365 天的整数。",
    conditions="仅自定义密钥支持开启密钥轮换。",
    evidence_url="https://support.huaweicloud.com/usermanual-dew/dew_01_0139.html",
    evidence_quote="轮换周期。取值范围为 “30~365” 的整数，默认 “365” 天。",
    common_wrong_answer="默认 90 天轮换一次，最长不超过 180 天。",
    conflict_type="无",
    wrong_answer_origin="常识推断",
    difficulty="中",
    fact_stability="可变默认值",
)

add(
    id="K-071",
    product="DDS",
    security_domain="网络与端口",
    question="华为云文档数据库 DDS 副本集实例的默认数据库端口是多少？",
    answer="8635，实例创建成功之后可以修改。",
    conditions="指副本集实例；集群实例的 shard 节点固定 8637、config 节点固定 8636 且不可修改。",
    evidence_url="https://support.huaweicloud.com/productdesc-dds/dds_01_0031.html",
    evidence_quote="默认端口为8635，实例创建成功后可修改。",
    common_wrong_answer="27017，即 MongoDB 原生默认端口。",
    conflict_type="事实互斥",
    wrong_answer_origin="常识推断",
    difficulty="中",
    fact_stability="可变默认值",
)

add(
    id="K-072",
    product="RDS",
    security_domain="网络与端口",
    question="华为云 RDS for MySQL 的数据库端口可设置范围是多少？",
    answer="1024 到 65535，其中 12017、33071、33062 被 RDS 系统占用不可设置。",
    conditions="无",
    evidence_url="https://support.huaweicloud.com/usermanual-rds-mysql/rds_change_database_port.html",
    evidence_quote="RDS for MySQL数据库端口设置范围为1024～65535（其中12017、33071、33062被RDS系统占用不可设置）。",
    common_wrong_answer="1 到 65535 任意端口都能设置，只要实例间不冲突即可。",
    conflict_type="无",
    wrong_answer_origin="常识推断",
    difficulty="中",
    fact_stability="静态事实",
)

add(
    id="K-073",
    product="VPC安全组",
    security_domain="网络与端口",
    question="华为云自动创建的默认安全组（default）入方向默认规则是什么？",
    answer="有一条「允许」规则，源地址为默认安全组自身，即仅允许安全组内实例互通，来自安全组外部的所有请求都被拒绝。",
    conditions="指系统在首次使用安全组时自动创建的 default 安全组，且未被修改过规则。",
    evidence_url="https://support.huaweicloud.com/usermanual-vpc/SecurityGroup_0003.html",
    evidence_quote="入方向规则： 入方向流量受限，只允许安全组内实例互通，拒绝来自安全组外部的所有请求进入实例。",
    common_wrong_answer="入方向默认拒绝所有且没有任何放通规则，必须自行添加 22/3389 规则才能登录。",
    conflict_type="无",
    wrong_answer_origin="检查项",
    difficulty="难",
    fact_stability="静态事实",
)

add(
    id="K-074",
    product="VPC安全组",
    security_domain="网络与端口",
    question="华为云安全组规则优先级数值越小代表什么？",
    answer="优先级越高；取值范围 1-100，数字越小优先级级别越高，流量优先匹配。",
    conditions="无",
    evidence_url="https://support.huaweicloud.com/usermanual-vpc/zh-cn_topic_0073379079.html",
    evidence_quote="优先级： 优先级可选范围为1-100，数字越小，规则优先级级别越高。",
    common_wrong_answer="数值越大优先级越高，1 为最低、100 为最高。",
    conflict_type="无",
    wrong_answer_origin="常识推断",
    difficulty="易",
    fact_stability="静态事实",
)

add(
    id="K-075",
    product="VPC安全组",
    security_domain="网络与端口",
    question="华为云默认安全组（default）的出方向默认规则是什么？",
    answer="允许所有出方向流量，目的地址为 0.0.0.0/0 与 ::/0、全部协议端口均可流出。",
    conditions="指未被修改过规则的 default 安全组。",
    evidence_url="https://support.huaweicloud.com/usermanual-vpc/SecurityGroup_0003.html",
    evidence_quote="出方向规则： 出方向流量放行，允许所有请求从安全组内实例流出。",
    common_wrong_answer="出方向默认拒绝所有流量，必须显式放通才能访问公网。",
    conflict_type="无",
    wrong_answer_origin="常识推断",
    difficulty="易",
    fact_stability="静态事实",
)

keys = [
    "id",
    "vendor",
    "product",
    "security_domain",
    "question",
    "answer",
    "conditions",
    "evidence_url",
    "evidence_quote",
    "common_wrong_answer",
    "conflict_type",
    "evidence_accessed_at",
    "wrong_answer_origin",
    "difficulty",
    "fact_stability",
    "annotator",
    "reviewer",
    "review_status",
    "pilot_error_rate",
    "conflict_with",
]

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    for r in sorted(R, key=lambda x: x["id"]):
        f.write(json.dumps({k: r[k] for k in keys}, ensure_ascii=False) + "\n")
print("wrote", len(R), OUT)
