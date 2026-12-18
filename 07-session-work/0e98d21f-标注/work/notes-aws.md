# AWS（K-076 ~ K-100）标注备注

产出：`annotated/aws.jsonl`，25 条，vendor 全为 `AWS`，安全域各 5 条
（身份与权限 076-080 / 对象存储公共访问 081-085 / 日志与审计 086-090 / 加密与密钥 091-095 / 网络与端口 096-100）。

## lint 结果

```
$ python3 lint.py annotated pages_aws
记录数 25
ERROR id 不连续/重复: 缺['K-001' ... 'K-075'] 多[] 重复[]
ERROR 1 / WARN 0
```

唯一 ERROR 是**跨云全局 id 连续性检查**（`lint.py` 固定期望 K-001~K-100，本任务只负责 AWS 25 条，
其余 75 条由阿里云/腾讯云/华为云任务写入 `annotated/`）。此时 `annotated/` 中还有并行任务写入的
`tencent.jsonl`（K-026~K-050），25 条 WARN 均来自该文件缺页面，与本文件无关：

```
$ python3 lint.py annotated pages_aws | grep -E "K-0(7[6-9]|8[0-9]|9[0-9])|K-100"
(无输出)
```

把该检查的期望范围临时收窄到 76-100 后：

```
$ python3 /tmp/lint25.py /tmp/aws_only pages_aws   # lint.py 副本：expect 改为 range(76,101)，目录仅放 aws.jsonl
记录数 25
ERROR 0 / WARN 0
exit=0
```

即本云 25 条的字段合法性、禁词、question 泄漏、quote 长度、vendor/域名匹配、quote 逐字子串、
事实级去重全部通过，且**无 WARN（25 条 quote 均已在 pages_aws 中校验到原文）**。

## 与预期答案不符而改写的条目（以官方原文为准）

| id | 原问题（预期答案） | 现状与原因 | 改写后的问题 |
|---|---|---|---|
| K-076 | 根用户是否属于 IAM 用户（不属于） | `id_root-user.html` 全文没有「root 不是 IAM 用户」这类表述，无法逐字取证；改用 IAM User Guide 明确写出的身份区分事实 | 「拥有管理员权限的 IAM 用户与账号根用户是同一个身份吗？」→ 不是同一身份（quote: *An IAM user with administrator permissions is not the same thing as the AWS account root user.*） |
| K-081 | 「2023 年 4 月之后」新建桶的 ACL 默认状态 | `about-object-ownership.html` 无 4 月时间点，只有「新建桶 ACL 默认禁用 / 默认 Bucket owner enforced」；去掉无法取证的时间前提 | 「新建的 S3 通用桶默认采用哪项 Object Ownership 设置？」→ Bucket owner enforced |
| K-082 | 新建桶默认「四项 Block Public Access 全部开启」 | `access-control-block-public-access.html` **没有**「四项默认开启」的表述（该页只说组织级只能四项统一开关、账号/桶级可单项设置）。原文可验证的默认事实是「新建桶/访问点/对象默认不允许公共访问」 | 「新建的 S3 桶、访问点和对象默认是否允许公共访问？」→ 不允许（并保留「可显式放开」为 conditions） |
| K-085 | 「2023 年 4 月之前」创建的桶默认 ACL | `acl-overview.html` 无时间点；改问该页可逐字取证的事实：默认 ACL 的授权内容 | 「启用 ACL 的桶上，创建桶/对象时默认 ACL 授予什么？」→ 只授予 owner FULL_CONTROL |
| K-089 | VPC Flow Logs 默认是否开启（默认关闭） | 现有 VPC 文档（flow-logs.html / flow-logs-basics.html / flow-logs-limitations.html）均无「默认关闭」字面表述，无法逐字取证；改为同产品同域、文档有明确默认值的可验证事实 | 「CLI 创建 Flow Log 未指定 `--max-aggregation-interval` 时默认聚合间隔？」→ 600 秒（Nitro 实例恒 ≤60 秒写进 conditions） |
| K-093 | 自动轮转「默认关闭 + 每年一次」 | 文档对「默认关闭」的表述是 *automatic key rotation is optional*（不是默认值语义），一句问句也无法同时问两件事；改为只问默认周期 | 「未指定 RotationPeriodInDays 时默认轮转周期？」→ 365 天 |
| K-094 | 「账号级」默认加密对新卷的影响 | AWS 文档明确该设置是 **Region 级**（`Encryption by default is a Region-specific setting.`），原问题的「账号级」前提是错的 | 「EBS 默认加密按什么范围生效？」→ 按 Region，且该 Region 内不能对单个卷/快照关闭 |
| K-096 | 默认安全组入站「无规则」 | **预期答案是错的**：`default-security-group.html` 的默认入站规则是「源为默认安全组自身（sg-id）+ 全协议全端口」 | 「默认安全组自带的入站规则允许来自哪里的流量？」→ 只允许源为该安全组自身 |
| K-087 | 新建跟踪默认只记管理事件（预期正确） | 原页面（创建向导页）只有操作步骤，无默认值语句；改用 CloudTrail 概念页的原文 | 问题不变 |

未改写、只是补充/更换了证据 URL 的：K-077（`id_users_create.html` 无「no permissions by default」，改用 `id_users.html`）、
K-088（`ServerLogs.html` 无默认值表述，改用 `enable-server-access-logging.html`）、
K-090（`cloudtrail-log-file-validation-intro.html` 无默认值，改用 `API_CreateTrail.html` 的 *The default is false*）、
K-095（`Overview.Encryption.html` 无默认值，改用 `API_CreateDBInstance.html` 的 *By default, it isn't encrypted*）。

## 每条实际证据 URL 与抓取状态

| id | evidence_url | 抓取状态 |
|---|---|---|
| K-076 | https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users.html | OK（9485 字符） |
| K-077 | https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users.html | OK（9485 字符） |
| K-078 | https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_account-policy.html | OK（11343 字符） |
| K-079 | https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html | OK（23457 字符） |
| K-080 | https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html | OK（3441 字符） |
| K-081 | https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html | OK（12978 字符） |
| K-082 | https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html | OK（22197 字符） |
| K-083 | https://docs.aws.amazon.com/AmazonS3/latest/userguide/default-bucket-encryption.html | OK（10075 字符） |
| K-084 | https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html | OK（14690 字符） |
| K-085 | https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html | OK（20128 字符） |
| K-086 | https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html | OK（4908 字符） |
| K-087 | https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-concepts.html | OK（60634 字符，新抓） |
| K-088 | https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html | OK（33188 字符，新抓） |
| K-089 | https://docs.aws.amazon.com/cli/latest/reference/ec2/create-flow-logs.html | OK（21662 字符，新抓） |
| K-090 | https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/API_CreateTrail.html | OK（15432 字符，新抓） |
| K-091 | https://docs.aws.amazon.com/kms/latest/developerguide/deleting-keys.html | OK（11482 字符） |
| K-092 | https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html | OK（17356 字符） |
| K-093 | https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html | OK（16027 字符） |
| K-094 | https://docs.aws.amazon.com/ebs/latest/userguide/encryption-by-default.html | OK（6694 字符） |
| K-095 | https://docs.aws.amazon.com/AmazonRDS/latest/APIReference/API_CreateDBInstance.html | OK（45876 字符，新抓） |
| K-096 | https://docs.aws.amazon.com/vpc/latest/userguide/default-security-group.html | OK（2865 字符，关键表已完整） |
| K-097 | https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html | OK（10080 字符） |
| K-098 | https://docs.aws.amazon.com/vpc/latest/userguide/infrastructure-security.html | OK（5789 字符，含对比表已完整） |
| K-099 | https://docs.aws.amazon.com/vpc/latest/userguide/default-network-acl.html | OK（2501 字符，关键规则表已完整） |
| K-100 | https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html | OK（4970 字符） |

K-096 / K-099 原抓取字符数虽偏小（2865 / 2501），但正文的「Default rules」「Default inbound/outbound rules」
表格均已完整抓到，关键句可直接逐字摘出，故未重新抓取。

## 取证方式说明（防「凭记忆写 quote」）

所有 `evidence_quote` 不是手敲的：由 `build_aws.py` 从抓取正文中按「起始标记 → 结束标记」切片得到，
生成时断言 `norm(quote) in norm(page_text)` 且长度落在 10–300，属机械可复现，非记忆转录。

## 证据文件整理

为让 `lint.py` 的 quote 校验对准每条记录的 `evidence_url`，`pages_aws/` 下 K-076/K-077/K-087/K-088/K-089/K-090/K-095
七个文件已替换为新抓取的对应页面（原文件备份在 `pages_aws_bak/`）。其余 18 条页面文件与原抓取一致。

## 其他

- K-095 的原文本身有官方拼写错误（页面写的是 `Specifes whether the DB instance is encrypted.`），
  quote 按逐字要求保留原样，未修正为 `Specifies`。
- 25 条 `conflict_type` 均为 `无`：本轮未对阿里云/腾讯云/华为云同事实做交叉取证，
  按规范「确实与他云事实互斥/条件不同才标」，不做无证据的互斥标注。
- `review_status=linted`（机械校验通过），`reviewer`/`pilot_error_rate` 按工作流字段保留固定值。
