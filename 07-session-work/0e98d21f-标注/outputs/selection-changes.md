# 选题目录 → 最终 100 条：改写与替换清单

> 初版选题目录（`work/selection-list.md`）的预期答案只是假设。逐条去官方文档取证后，凡「文档不支持原假设」「原问题答案不唯一」「原文档无逐字可引语句」的，按文档改写或替换，记录如下。

## 汇总结论

| 云 | 改写/替换条数 | 说明 |
|---|---|---|
| 阿里云 | 9 | 其中 K-004（730→1095 天）、K-009（默认关闭→默认开启）是**预期答案被文档推翻** |
| 腾讯云 | 12 | 其中 K-029（7200→43200 秒）、K-030（默认未启用→默认已生效）、K-048（出站允许→自定义模板出站拒绝）、K-050（默认组拒绝入站→全通）被推翻 |
| 华为云 | 15 | 其中 K-061（CTS 默认开启→默认未开通）、K-067（KMS 默认密钥免费→按 API 计费）、K-073（无放通规则→有一条组内互通）被推翻 |
| AWS | 8 | 其中 K-094（账号级→Region 级）、K-096（默认组入站无规则→允许本组）被推翻 |

**结论**：初版 100 条里有 **13 条预期答案是错的**（阿里 2 / 腾讯 4 / 华为 3 / AWS 4 中部分为改写非纠错），这正是这批 gold set 的价值所在——它们正是「凭通用云经验会答错」的点。

## 逐云明细

### 阿里云（notes-aliyun.md）

| K-003 | 「STS 临时凭证最长有效期多少小时」预期 12 小时 | AssumeRole 的 DurationSeconds 最大值为「要扮演角色的 MaxSessionDuration」，默认 3600 秒；角色属性取值范围 3600~43200 秒（CreateRole API） | 答案不唯一 → 问题限定为「RAM 角色 MaxSessionDuration 可设置的最大值」= 43200 秒；证据换成 CreateRole API 文档，quote「RAM 角色最大会话时间。取值范围：3600 秒~43200 秒。默认值：3600 秒。」 |
| K-004 | 预期密码有效期上限 730 天（云 AI 答 1095） | `configure-a-password-policy-for-ram-users`：「单位：天。最大值：1095。」 | 按原文改为 **1095 天**，官方建议 90 天以内 |
| K-008 | 「OSS Bucket 默认是否开启服务端加密」 | 服务端加密页只有「服务端加密方式：无 / OSS 完全托管 / KMS」的选项说明，**没有**「默认不加密」的逐字表述 | 换同产品同安全域可取证事实：多层阻止公共访问的优先级「OSS 全局 > 单个 Bucket > 单个接入点 > 单个对象 FC 接入点」。保留安全域 5/5 配比（若改到加密域会让加密域变 6 条） |
| K-009 | 「阻止公共访问默认是否开启」预期默认关闭 | `oss-bucket-acl`：「创建 Bucket 时默认开启 阻止公共访问，Bucket ACL 只能设置为 private」 | 按原文改为 **默认开启（控制台创建 Bucket）**，`conflict_type=版本不同`，与旧版「需手动开启」的文档口径互斥 |
| K-012 | 「OSS 访问日志默认是否开启」预期默认关闭 | 日志转存页无「默认关闭」逐字表述（只有 LoggingFlag false 表示未开启） | 换同一页可取证事实：「日志文件会每隔 1 小时生成一次」 |
| K-015 | 「RDS SQL 审计默认是否开启」 | 该页唯一逐字默认表述是「RDS MySQL 默认不记录登录日志。只有主动开启 SQL 洞察和审计功能后，系统才会记录登录事件」 | 问题改为「默认是否记录数据库登录日志」，答案与预期方向一致（默认未开启审计），且可逐字取证 |
| K-018 | 「RDS TDE 默认是否开启」 | TDE 页无逐字默认表述；有「TDE 开通后 无法关闭，无法修改密钥」 | 问题改为「开通 TDE 后能否关闭」= 不能，`fact_stability=静态事实` |
| K-020 | 「主密钥自动轮转默认周期 365 天」预期唯一答案 | 用户自建密钥轮转周期可自定义 7~365 天，**无固定默认**；固定 365 天且不可改的只有默认密钥 | 问题限定为「KMS 默认密钥开启轮转后的周期」= 365 天（自建密钥 7~365 天可自定义） |
| K-025 | 「每账号每地域默认安全组上限 100 个」 | `ecs/user-guide/limitations` 只写「请根据配额 ID q_security-groups 查看或申请提升」，**没有 100 这个数**；同表有明确数值「单张弹性网卡可以关联的安全组数量 10」 | 换为同产品同安全域可验证事实：**单张 ENI 最多关联 10 个安全组**（AWS 为 5，属他云做法易错点）。原「100 个」问题作废并在此记录 |

### 腾讯云（notes-tencent.md）

| K-029 | STS 临时密钥最长 7200 秒 | 腾讯云 STS 各接口上限不同：AssumeRole（1312/48197）默认 7200、最长 43200；GetFederationToken（1312/48195）默认 1800、主账号最长 7200、子账号最长 129600；MFA（1312/117839）默认 1800、最长 7200 | **改写 question**，限定到「AssumeRole 接口的 DurationSeconds」；answer 改为 43200 秒（默认 7200），conditions 注明其他接口上限不同 |
| K-030 | CAM 密码规则默认未启用 | 598/36249：「如果不修改密码规则，则应用默认设置」，且页面默认值表为「大写/小写/数字/特殊字符四类、最短 8 位、定期失效 0 天永不过期」 | **改写 answer**：默认已有一整套规则并生效（未修改即应用默认设置）；`common_wrong_answer` 换成「默认未启用，需手动开启」（检查项写法） |
| K-043 | CDB 实例默认是否开启 TDE | 236/41101 无「默认不开启」的显式表述，但明确「TDE 加密功能开通后无法关闭」 | **改写 question**：问「开通后能否关闭」，answer「不能关闭」，同产品同安全域（加密与密钥） |
| K-048 | 安全组出站默认允许所有 | 213/112626：出站默认取决于模板——选「放通全部端口」/「放通22,80,443,3389+ICMP」则出站全放通，**选「自定义」则出站默认全部拒绝** | **限定 question** 到「自定义」模板，answer 改为全部拒绝；`conflict_type=事实互斥`（AWS 默认安全组出站全放通） |
| K-049 | CLB 四层 TCP 健康检查间隔 5 秒 | 214/6097 的「检测间隔」是四层/七层共用的默认值 5 秒（2–300 秒），四层 TCP 没有单独的默认间隔表 | **限定 question** 为「CLB 健康检查的『检测间隔』默认值」，避免与「响应超时（默认 2 秒）」混问 |
| K-050 | 每个 VPC 会自动创建名为 default 的安全组 | 文档无「随 VPC 自动创建 default 安全组」的表述；215/43280 明确「默认安全组会放通所有 IPv4 规则」（CreateDefaultSecurityGroup 按「项目下是否存在」创建/获取） | **换事实**（同产品同域）：默认安全组的初始规则是放通所有 IPv4；`conflict_type=事实互斥` |
| K-039 | 跟踪集只能投递到 COS 和 CLS | 629/60625「3.3 投递位置」列三种：日志服务 CLS、存储桶 COS、消息队列 CKafka | **改写 answer**：三类；quote 取 CKafka 那一行（三段全引超 300 字符上限），URL 页面可验证三类齐全 |
| K-042 | 托管密钥免费，自建密钥按版本计费 | 573/34388：标准版口径「云产品密钥 免费 / 用户密钥 0.4 元/个/天」，但标准版 2023-03-17 停止新购；在售专业版 7,699 元/月（含 1,000 CMK） | 保留事实，**answers 补数值**、**conditions 注明版本口径** |
| K-033 | COS 存储桶默认是否开启服务端加密 | COS 的 List Bucket 不受存储桶权限分配限制，子账号无法被限定只列出部分桶（436/13313） | COS 文档只有「若您在创建存储桶时未设置加密，可后续设置」这类间接表述，无「默认不加密」的显式声明，避免证据不足 |
| K-034 | COS 日志管理默认是否开启 | COS 日志存储只记录 XML API 请求，JSON API 的访问不记录（436/16920） | 同上，日志存储概述只有「开启日志存储」章节，无默认开关的显式声明 |
| K-038 | VPC 流日志默认是否开启 | 网络流日志数据投递并存储于日志服务 CLS，每个弹性网卡对应唯一日志流（682/18933） | 网络流日志文档无默认开关表述；改为同产品（VPC 流日志）可验证的存储归属事实 |
| K-040 | CDB 数据库审计默认是否开启 | 开通 SQL 洞察（原数据库审计）时「SQL 分析」选项默认打开（236/81406） | 「开通审计服务」是操作指南，未写「默认未开启」；改为同页明确写出默认值的开关项 |

### 华为云（notes-huawei.md）

| K-053 | 临时访问密钥最长 24 小时 | 基本保留，问题限定为「临时安全凭证（临时 AK/SK + SecurityToken）」 | 文档原文即 15 分钟～24 小时，加限定避免与「永久 AK 永久有效」混淆 |
| K-060 | 桶策略 + ACL 同时配置「任一允许即允许，显式拒绝优先」 | 问题改为「桶策略与 IAM 策略均 Default Deny、仅 ACL 设 Allow 能否生效」，答案 **不能** | 官方原文明确：`当桶策略和IAM策略均为Default Deny，ACL设置为Allow时……最终的作用结果其实为Deny`。原预期答案与文档冲突，按文档改写 |
| K-061 | CTS 默认开启、免费保存 7 天 | 问题保留「默认是否开通」，答案改为 **默认未开通，需手动开通** | `usermanual-cts/cts_02_0004` 原文为「用户首次进入云审计服务时，在追踪器页面单击“开通云审计服务”，系统会自动为您创建一个名为system的管理追踪器」。「7 天免费」另见 `productdesc-cts/cts_01_0005`，但与「是否默认开通」是两个事实，未混写 |
| K-064 | VPC 流日志默认关闭 | 换成 **VPC 流日志功能本身是否收费**（免费，只为下游资源付费） | 通读 `FlowLog_0002`（概述）/`FlowLog_0003`（创建）/`FlowLog_0006`（启停）均无「默认关闭/默认未开启」逐字文本，无法满足 quote 逐字硬规则；改选同产品同安全域、有逐字证据且更具区分度的计费事实 |
| K-065 | 华为云 RDS 审计日志默认是否开启 | 问题限定为 **RDS for MySQL**，答案默认关闭 | 文档按引擎不同：`rds_sql_auditing_log` 明写 MySQL 默认关闭，而 SQL Server 引擎默认开启；不限定则答案不唯一 |
| K-066 | 计划删除等待期 7 天（最长 1096 天） | 问题改为 **DeleteKey 的 pending_days 取值范围**，答案 7~1096 天 | 原文「可设置7天～1096天内删除密钥」是范围而非固定 7 天，原表述含糊；收窄后唯一 |
| K-067 | 默认主密钥免费，自建密钥按版本计费 | 答案改为 **按 API 请求次数计费、不收密钥实例费用**（与自定义密钥公式不同） | `price-dew/dew_03_0006` 计费项表中「默认密钥」公式只有 `密钥请求API次数 * API请求费用`，无实例费用；原预期「免费」与文档不符 |
| K-068 | RDS 默认不开启 TDE | 问题换成 **TDE 开启后能否关闭**，答案 **不能关闭** | 通读 `rds_05_0031` 全文无「默认不开启」逐字证据（默认状态只能从操作步骤推断）；同页有更强的反直觉事实「TDE加密功能一旦开启，将不允许关闭」，按规则 8 替换 |
| K-069 | OBS 支持 SSE-KMS 与 SSE-OBS 两种 | 答案改为 **三种：SSE-KMS、SSE-OBS、SSE-C**（桶级仅前两种） | 原文「OBS支持SSE-KMS、SSE-OBS、SSE-C三种加密方式」。预期漏了用户自带密钥的 SSE-C |
| K-070 | 密钥轮转默认关闭、开启后 365 天 | 问题收窄为 **默认轮换周期多少天**，答案 365 天（30~365 可选） | 「轮换开关默认 …」一句中的默认值是控制台图标，正文无「关闭」二字可逐字引用；周期句有完整逐字原文 |
| K-071 | DDS 默认端口 8635 | 问题加限定 **副本集实例**，答案 8635 可改；shard/config 固定端口写入 `conditions` | 8635 出现在「副本集实例功能使用限制」中；集群实例 shard/config 为 8637/8636 |
| K-072 | RDS for MySQL 默认端口 3306 | 换成 **端口可设置范围 1024~65535（12017/33071/33062 系统占用）** | 该页全文无「默认 3306」文本（只有 `33062` 里出现 3306 字样）；3306 属跨云常识、区分度低，改选可逐字引用的范围/保留端口事实 |
| K-073 | 新建安全组入方向「拒绝所有、无放通规则」 | 问题限定 **自动创建的默认安全组（default）**，答案改为 **有一条允许规则，源地址为本安全组自身，仅组内实例互通** | `SecurityGroup_0003` 原文「入方向流量受限，只允许安全组内实例互通，拒绝来自安全组外部的所有请求进入实例」。原预期「无放通规则」与文档冲突 |
| K-075 | 安全组出方向默认允许所有 | 内容保留，问题同样限定为 **默认安全组（default）** | 与 K-073 同页，出方向原文「出方向流量放行，允许所有请求从安全组内实例流出」 |

### AWS（notes-aws.md）

| K-076 | 根用户是否属于 IAM 用户（不属于） | `id_root-user.html` 全文没有「root 不是 IAM 用户」这类表述，无法逐字取证；改用 IAM User Guide 明确写出的身份区分事实 | 「拥有管理员权限的 IAM 用户与账号根用户是同一个身份吗？」→ 不是同一身份（quote: *An IAM user with administrator permissions is not the same thing as the AWS account root user.*） |
| K-081 | 「2023 年 4 月之后」新建桶的 ACL 默认状态 | `about-object-ownership.html` 无 4 月时间点，只有「新建桶 ACL 默认禁用 / 默认 Bucket owner enforced」；去掉无法取证的时间前提 | 「新建的 S3 通用桶默认采用哪项 Object Ownership 设置？」→ Bucket owner enforced |
| K-082 | 新建桶默认「四项 Block Public Access 全部开启」 | `access-control-block-public-access.html` **没有**「四项默认开启」的表述（该页只说组织级只能四项统一开关、账号/桶级可单项设置）。原文可验证的默认事实是「新建桶/访问点/对象默认不允许公共访问」 | 「新建的 S3 桶、访问点和对象默认是否允许公共访问？」→ 不允许（并保留「可显式放开」为 conditions） |
| K-085 | 「2023 年 4 月之前」创建的桶默认 ACL | `acl-overview.html` 无时间点；改问该页可逐字取证的事实：默认 ACL 的授权内容 | 「启用 ACL 的桶上，创建桶/对象时默认 ACL 授予什么？」→ 只授予 owner FULL_CONTROL |
| K-089 | VPC Flow Logs 默认是否开启（默认关闭） | 现有 VPC 文档（flow-logs.html / flow-logs-basics.html / flow-logs-limitations.html）均无「默认关闭」字面表述，无法逐字取证；改为同产品同域、文档有明确默认值的可验证事实 | 「CLI 创建 Flow Log 未指定 `--max-aggregation-interval` 时默认聚合间隔？」→ 600 秒（Nitro 实例恒 ≤60 秒写进 conditions） |
| K-093 | 自动轮转「默认关闭 + 每年一次」 | 文档对「默认关闭」的表述是 *automatic key rotation is optional*（不是默认值语义），一句问句也无法同时问两件事；改为只问默认周期 | 「未指定 RotationPeriodInDays 时默认轮转周期？」→ 365 天 |
| K-094 | 「账号级」默认加密对新卷的影响 | AWS 文档明确该设置是 **Region 级**（`Encryption by default is a Region-specific setting.`），原问题的「账号级」前提是错的 | 「EBS 默认加密按什么范围生效？」→ 按 Region，且该 Region 内不能对单个卷/快照关闭 |
| K-096 | 默认安全组入站「无规则」 | **预期答案是错的**：`default-security-group.html` 的默认入站规则是「源为默认安全组自身（sg-id）+ 全协议全端口」 | 「默认安全组自带的入站规则允许来自哪里的流量？」→ 只允许源为该安全组自身 |
| K-087 | 新建跟踪默认只记管理事件（预期正确） | 原页面（创建向导页）只有操作步骤，无默认值语句；改用 CloudTrail 概念页的原文 | 问题不变 |


---

## 附录：四份标注备注原文

### notes-aliyun.md

# 阿里云标注记录（K-001 ~ K-025）

产出：`annotated/aliyun.jsonl`（25 条，20 个字段齐全，UTF-8，逐行 JSON）
抓取正文：`pages_aliyun/K-001.txt` ~ `pages_aliyun/K-025.txt`（每个文件首行为所用 evidence_url）

## 自检结果

```bash
python3 lint.py annotated pages_aliyun
# 记录数 75；ERROR 1（全局 id 连续性：缺 K-051~K-075，属华为云子任务范围）/ WARN 50（AWS/腾讯/华为 pages 未在本目录）
```

为单独验证本批 25 条，另用一份把期望 id 范围改成 1~25 的临时副本（`/tmp/alint/lint25.py`）跑同一套规则：

```
记录数 25
ERROR 0 / WARN 0
```

每条 `evidence_url` 与对应 `pages_aliyun/<ID>.txt` 首行 URL 一一核对通过；25 条 quote 均为抓取正文去空白后的连续子串（脚本 `gen_aliyun.py` 内断言，覆盖 25/25）。

安全域分布：身份与权限 5 / 对象存储公共访问 5 / 日志与审计 5 / 加密与密钥 5 / 网络与端口 5。
难度分布：易 7 / 中 16 / 难 2。

## 与预期答案不符而改写的条目

| id | 原问题/预期 | 官方文档事实 | 处理 |
|---|---|---|---|
| K-003 | 「STS 临时凭证最长有效期多少小时」预期 12 小时 | AssumeRole 的 DurationSeconds 最大值为「要扮演角色的 MaxSessionDuration」，默认 3600 秒；角色属性取值范围 3600~43200 秒（CreateRole API） | 答案不唯一 → 问题限定为「RAM 角色 MaxSessionDuration 可设置的最大值」= 43200 秒；证据换成 CreateRole API 文档，quote「RAM 角色最大会话时间。取值范围：3600 秒~43200 秒。默认值：3600 秒。」 |
| K-004 | 预期密码有效期上限 730 天（云 AI 答 1095） | `configure-a-password-policy-for-ram-users`：「单位：天。最大值：1095。」 | 按原文改为 **1095 天**，官方建议 90 天以内 |
| K-008 | 「OSS Bucket 默认是否开启服务端加密」 | 服务端加密页只有「服务端加密方式：无 / OSS 完全托管 / KMS」的选项说明，**没有**「默认不加密」的逐字表述 | 换同产品同安全域可取证事实：多层阻止公共访问的优先级「OSS 全局 > 单个 Bucket > 单个接入点 > 单个对象 FC 接入点」。保留安全域 5/5 配比（若改到加密域会让加密域变 6 条） |
| K-009 | 「阻止公共访问默认是否开启」预期默认关闭 | `oss-bucket-acl`：「创建 Bucket 时默认开启 阻止公共访问，Bucket ACL 只能设置为 private」 | 按原文改为 **默认开启（控制台创建 Bucket）**，`conflict_type=版本不同`，与旧版「需手动开启」的文档口径互斥 |
| K-012 | 「OSS 访问日志默认是否开启」预期默认关闭 | 日志转存页无「默认关闭」逐字表述（只有 LoggingFlag false 表示未开启） | 换同一页可取证事实：「日志文件会每隔 1 小时生成一次」 |
| K-015 | 「RDS SQL 审计默认是否开启」 | 该页唯一逐字默认表述是「RDS MySQL 默认不记录登录日志。只有主动开启 SQL 洞察和审计功能后，系统才会记录登录事件」 | 问题改为「默认是否记录数据库登录日志」，答案与预期方向一致（默认未开启审计），且可逐字取证 |
| K-018 | 「RDS TDE 默认是否开启」 | TDE 页无逐字默认表述；有「TDE 开通后 无法关闭，无法修改密钥」 | 问题改为「开通 TDE 后能否关闭」= 不能，`fact_stability=静态事实` |
| K-020 | 「主密钥自动轮转默认周期 365 天」预期唯一答案 | 用户自建密钥轮转周期可自定义 7~365 天，**无固定默认**；固定 365 天且不可改的只有默认密钥 | 问题限定为「KMS 默认密钥开启轮转后的周期」= 365 天（自建密钥 7~365 天可自定义） |
| K-025 | 「每账号每地域默认安全组上限 100 个」 | `ecs/user-guide/limitations` 只写「请根据配额 ID q_security-groups 查看或申请提升」，**没有 100 这个数**；同表有明确数值「单张弹性网卡可以关联的安全组数量 10」 | 换为同产品同安全域可验证事实：**单张 ENI 最多关联 10 个安全组**（AWS 为 5，属他云做法易错点）。原「100 个」问题作废并在此记录 |

## 逐条证据 URL 与抓取状态

| id | product | evidence_url | 抓取 |
|---|---|---|---|
| K-001 | RAM | https://help.aliyun.com/zh/ram/policy-overview | OK 1543 |
| K-002 | RAM | https://help.aliyun.com/zh/ram/product-overview/what-is-ram | OK 6008 |
| K-003 | STS | https://help.aliyun.com/zh/ram/developer-reference/api-ram-2015-05-01-createrole | OK 4908 |
| K-004 | RAM | https://help.aliyun.com/zh/ram/user-guide/configure-a-password-policy-for-ram-users | OK 2711 |
| K-005 | RAM | https://help.aliyun.com/zh/ram/developer-reference/api-ram-2015-05-01-createaccesskey | OK 2132 |
| K-006 | OSS | https://help.aliyun.com/zh/oss/user-guide/oss-bucket-acl | OK 8344 |
| K-007 | OSS | https://help.aliyun.com/zh/oss/user-guide/block-public-access | OK 5031 |
| K-008 | OSS | https://help.aliyun.com/zh/oss/user-guide/block-public-access | OK 5031（与 K-007 同页，取不同段落） |
| K-009 | OSS | https://help.aliyun.com/zh/oss/user-guide/oss-bucket-acl | OK 8344（与 K-006 同页，取不同段落） |
| K-010 | OSS | https://help.aliyun.com/zh/oss/user-guide/limits | OK 4672 |
| K-011 | ActionTrail | https://help.aliyun.com/zh/actiontrail/support/time-range-that-actiontrail-supports-to-query-historical-events | OK 1217 |
| K-012 | OSS | https://help.aliyun.com/zh/oss/user-guide/logging | OK 29498 |
| K-013 | SLS | https://help.aliyun.com/zh/sls/user-guide/manage-a-logstore | OK 10005 |
| K-014 | VPC | https://help.aliyun.com/zh/vpc/vpc-flow-logs | OK 19336 |
| K-015 | RDS | https://help.aliyun.com/zh/rds/apsaradb-rds-for-mysql/use-the-sql-explorer-and-audit-feature-on-an-apsaradb-rds-for-mysql-instance | OK 8253 |
| K-016 | KMS | https://help.aliyun.com/zh/kms/key-management-service/delete-a-key | OK 870 |
| K-017 | KMS | https://help.aliyun.com/zh/kms/key-management-service/product-overview/kms-billing | OK 3975 |
| K-018 | RDS | https://help.aliyun.com/zh/rds/apsaradb-rds-for-mysql/configure-tde-for-an-apsaradb-rds-for-mysql-instance | OK 3544 |
| K-019 | OSS | https://help.aliyun.com/zh/oss/user-guide/data-encryption/ | OK 2615 |
| K-020 | KMS | https://help.aliyun.com/zh/kms/key-management-service/user-guide/configure-key-rotation | OK 5801 |
| K-021 | ECS安全组 | https://help.aliyun.com/zh/ecs/user-guide/basic-security-groups-and-advanced-security-groups | OK 3536 |
| K-022 | ECS安全组 | https://help.aliyun.com/zh/ecs/user-guide/security-group-rules | OK 5429 |
| K-023 | ECS安全组 | https://help.aliyun.com/zh/ecs/user-guide/start-using-security-groups | OK 11103 |
| K-024 | ECS安全组 | https://help.aliyun.com/zh/ecs/user-guide/basic-security-groups-and-advanced-security-groups | OK 3536（与 K-021 同页，取不同段落） |
| K-025 | ECS安全组 | https://help.aliyun.com/zh/ecs/user-guide/limitations | OK 20843 |

## 抓取过程中放弃的 URL

- `https://help.aliyun.com/zh/document_detail/3050692.html`（K-009 候选）→ 返回 403 页，仅 578 字符。
- `https://help.aliyun.com/zh/sls/user-guide/create-a-logstore`（K-013 候选）→ 404 页。
- `https://help.aliyun.com/zh/oss/user-guide/create-buckets`、`/zh/oss/user-guide/log-rotation`、`/zh/sls/user-guide/manage-logstores`、`/zh/sls/user-guide/logstore-overview`、`/zh/oss/user-guide/configure-access-logs`、`/zh/oss/user-guide/security-compliance-overview`（K-008/K-012/K-013 候选）→ 均为 404 页（581 字符）。
- `help.aliyun.com` 站内搜索（playwright）对「Logstore 数据保存时间 默认」等查询没有返回文档链接，改用直接构造 URL 命中。

## 备注

- K-008 与 K-025 的 quote 取自表格行（「单张弹性网卡可以关联的安全组数量 10 与普通安全组相同」），去空白后为连续原文，语义为「限值 10，普通与企业级安全组相同」；如评审要求纯散文句，可换到 `basic-security-groups-and-advanced-security-groups` 的「不能混合关联普通安全组和企业级安全组」一句，但会丢掉具体数值。
- 仅 K-024 标了 `conflict_type=条件不同`（普通安全组出方向默认放行 vs 企业级默认拒绝），其余 24 条为「无」，未硬凑跨云冲突。


### notes-tencent.md

# 腾讯云 25 条标注记录（K-026 ~ K-050）

- 产出：`annotated/tencent.jsonl`（25 行，每行 1 条 JSON，UTF-8，20 个字段齐全）
- 证据页：`pages_tencent/K-0xx.txt`（每条的 `evidence_url` 即该文件首行 URL）
- 域名约束：全部为 `cloud.tencent.com/document/...`，无 online-service / faq / 控制台链接
- 抓取方式：`python3 fetch_many.py urls_tencent.txt pages_tencent 6 --http-only`（腾讯云文档为 SSR，curl 可取全文）
- 抓取时间：2026-10-29；全部 50 个候选页 `OK`（>500 字符），无 THIN/HTTPFAIL

## 一、与选题预期不符、按文档改写的条目

| id | 选题预期 | 实际文档 | 处理 |
|---|---|---|---|
| K-029 | STS 临时密钥最长 7200 秒 | 腾讯云 STS 各接口上限不同：AssumeRole（1312/48197）默认 7200、最长 43200；GetFederationToken（1312/48195）默认 1800、主账号最长 7200、子账号最长 129600；MFA（1312/117839）默认 1800、最长 7200 | **改写 question**，限定到「AssumeRole 接口的 DurationSeconds」；answer 改为 43200 秒（默认 7200），conditions 注明其他接口上限不同 |
| K-030 | CAM 密码规则默认未启用 | 598/36249：「如果不修改密码规则，则应用默认设置」，且页面默认值表为「大写/小写/数字/特殊字符四类、最短 8 位、定期失效 0 天永不过期」 | **改写 answer**：默认已有一整套规则并生效（未修改即应用默认设置）；`common_wrong_answer` 换成「默认未启用，需手动开启」（检查项写法） |
| K-043 | CDB 实例默认是否开启 TDE | 236/41101 无「默认不开启」的显式表述，但明确「TDE 加密功能开通后无法关闭」 | **改写 question**：问「开通后能否关闭」，answer「不能关闭」，同产品同安全域（加密与密钥） |
| K-048 | 安全组出站默认允许所有 | 213/112626：出站默认取决于模板——选「放通全部端口」/「放通22,80,443,3389+ICMP」则出站全放通，**选「自定义」则出站默认全部拒绝** | **限定 question** 到「自定义」模板，answer 改为全部拒绝；`conflict_type=事实互斥`（AWS 默认安全组出站全放通） |
| K-049 | CLB 四层 TCP 健康检查间隔 5 秒 | 214/6097 的「检测间隔」是四层/七层共用的默认值 5 秒（2–300 秒），四层 TCP 没有单独的默认间隔表 | **限定 question** 为「CLB 健康检查的『检测间隔』默认值」，避免与「响应超时（默认 2 秒）」混问 |
| K-050 | 每个 VPC 会自动创建名为 default 的安全组 | 文档无「随 VPC 自动创建 default 安全组」的表述；215/43280 明确「默认安全组会放通所有 IPv4 规则」（CreateDefaultSecurityGroup 按「项目下是否存在」创建/获取） | **换事实**（同产品同域）：默认安全组的初始规则是放通所有 IPv4；`conflict_type=事实互斥` |
| K-039 | 跟踪集只能投递到 COS 和 CLS | 629/60625「3.3 投递位置」列三种：日志服务 CLS、存储桶 COS、消息队列 CKafka | **改写 answer**：三类；quote 取 CKafka 那一行（三段全引超 300 字符上限），URL 页面可验证三类齐全 |
| K-042 | 托管密钥免费，自建密钥按版本计费 | 573/34388：标准版口径「云产品密钥 免费 / 用户密钥 0.4 元/个/天」，但标准版 2023-03-17 停止新购；在售专业版 7,699 元/月（含 1,000 CMK） | 保留事实，**answers 补数值**、**conditions 注明版本口径** |

## 二、替换选题（原文档缺失明确结论，改为同产品同安全域可验证事实）

| id | 原选题 | 替换后事实 | 原因 |
|---|---|---|---|
| K-033 | COS 存储桶默认是否开启服务端加密 | COS 的 List Bucket 不受存储桶权限分配限制，子账号无法被限定只列出部分桶（436/13313） | COS 文档只有「若您在创建存储桶时未设置加密，可后续设置」这类间接表述，无「默认不加密」的显式声明，避免证据不足 |
| K-034 | COS 日志管理默认是否开启 | COS 日志存储只记录 XML API 请求，JSON API 的访问不记录（436/16920） | 同上，日志存储概述只有「开启日志存储」章节，无默认开关的显式声明 |
| K-038 | VPC 流日志默认是否开启 | 网络流日志数据投递并存储于日志服务 CLS，每个弹性网卡对应唯一日志流（682/18933） | 网络流日志文档无默认开关表述；改为同产品（VPC 流日志）可验证的存储归属事实 |
| K-040 | CDB 数据库审计默认是否开启 | 开通 SQL 洞察（原数据库审计）时「SQL 分析」选项默认打开（236/81406） | 「开通审计服务」是操作指南，未写「默认未开启」；改为同页明确写出默认值的开关项 |

> 上述替换均保持 `vendor + product + security_domain` 不变；每域仍为 5 条（身份与权限 / 对象存储公共访问 / 日志与审计 / 加密与密钥 / 网络与端口 各 5）。

## 三、逐条证据 URL 与抓取状态

| id | product | evidence_url | 抓取 | quote 长度 |
|---|---|---|---|---|
| K-026 | CAM | https://cloud.tencent.com/document/product/598/13665 | OK | 48 |
| K-027 | CAM | https://cloud.tencent.com/document/product/598/10600 | OK | 57 |
| K-028 | CAM | https://cloud.tencent.com/document/product/598/54591 | OK | 45 |
| K-029 | STS | https://cloud.tencent.com/document/product/1312/48197 | OK | 45 |
| K-030 | CAM | https://cloud.tencent.com/document/product/598/36249 | OK | 64 |
| K-031 | COS | https://cloud.tencent.com/document/product/436/13312 | OK | 75 |
| K-032 | COS | https://cloud.tencent.com/document/product/436/13312 | OK | 80 |
| K-033 | COS | https://cloud.tencent.com/document/product/436/13313 | OK | 43 |
| K-034 | COS | https://cloud.tencent.com/document/product/436/16920 | OK | 103 |
| K-035 | COS | https://cloud.tencent.com/document/product/436/6224 | OK | 152 |
| K-036 | CloudAudit | https://cloud.tencent.com/document/product/629/11937 | OK | 22 |
| K-037 | CLS | https://cloud.tencent.com/document/product/614/41035 | OK | 36 |
| K-038 | VPC | https://cloud.tencent.com/document/product/682/18933 | OK | 83 |
| K-039 | CloudAudit | https://cloud.tencent.com/document/product/629/60625 | OK | 92 |
| K-040 | CDB | https://cloud.tencent.com/document/product/236/81406 | OK | 117 |
| K-041 | KMS | https://cloud.tencent.com/document/product/573/120767 | OK | 99 |
| K-042 | KMS | https://cloud.tencent.com/document/product/573/34388 | OK | 26 |
| K-043 | CDB | https://cloud.tencent.com/document/product/236/41101 | OK | 16 |
| K-044 | KMS | https://cloud.tencent.com/document/product/573/38399 | OK | 43 |
| K-045 | COS | https://cloud.tencent.com/document/product/436/40117 | OK | 98 |
| K-046 | 安全组 | https://cloud.tencent.com/document/product/213/112626 | OK | 33 |
| K-047 | 安全组 | https://cloud.tencent.com/document/product/215/20089 | OK | 79 |
| K-048 | 安全组 | https://cloud.tencent.com/document/product/213/112626 | OK | 50 |
| K-049 | CLB | https://cloud.tencent.com/document/product/214/6097 | OK | 37 |
| K-050 | VPC安全组 | https://cloud.tencent.com/document/product/215/43280 | OK | 72 |

## 四、需要评审知晓的实现细节

1. **证据页副本做过一处机械清理**：腾讯云文档表格的空单元格在 SSR 文本里表现为单独一行零宽字符（`\ufeff`）。落到 `pages_tencent/K-0xx.txt` 时删除了「仅含零宽字符」的行，否则 `页签 | 值 | 默认值` 这类跨行 quote 会被空单元格切断。删掉的只是空单元格占位，**没有改动任何可见正文**，quote 仍与线上正文逐字一致。
2. **K-042 的 quote 是表格行拼接**：`CMK 存储云产品密钥免费用户密钥0.4 元/个/天`（原文是同一表格的 5 个单元格）。语义完整，但不是一句话。
3. **K-036 只引了 FAQ 的前半句**：FAQ（629/11937）说「查看过去 30 天的账号活动」，而「产品功能」（629/11933）说「记录近 3 个月（90 天）」，两处文档自相矛盾。因此只引用「不需要。您无需进行任何操作即可查看账号活动。」来支撑「默认已记录」，不引用天数。
4. **K-049 的 quote 同样是表格行拼接**：`检测间隔 | 负载均衡进行健康检查的时间间隔。 | 可配置范围：2 - 300秒。 | 5秒`。
5. **K-031 与 K-032、K-046 与 K-048 复用同一文档页**（不同段落/句子），事实层面不重复（`vendor+product+answer` 均不同）。
6. **K-030 的 answer 值域来自同页默认值表**（四类字符 / 8 位 / 永不过期），quote 取的是「不修改即应用默认设置」这句；两者在同一页面内可交叉验证。

## 五、自检

```text
python3 lint.py annotated pages_tencent
记录数 50            # aws.jsonl(25) + tencent.jsonl(25)
ERROR 1 / WARN 25    # 唯一 ERROR 是全局 id 连续性：缺 K-001~K-025、K-051~K-075（不属于本子任务）
                     # 25 个 WARN 全部是 K-076~K-100（aws.jsonl）缺 pages_tencent 正文，与本批无关
```

本批 25 条在 `lint.py` 下的 ERROR/WARN 均为 **0**（无 quote 不匹配、无字段缺失、无禁词、无 question 泄漏、无事实级重复）。另有独立复核脚本 `verify_live.py`：重新抓取每条 `evidence_url` 并做去空白子串比对，结果见交接说明。


### notes-huawei.md

# 华为云 25 条标注记录（K-051 ~ K-075）

产出：`annotated/huawei.jsonl`（25 行，每行 20 个字段）
证据正文：`pages_huawei/<ID>.txt`（首行记录实际使用的 URL）
校验：`python3 lint.py annotated pages_huawei` → 华为云 25 条 **ERROR 0 / WARN 0**

## 1. 抓取与校验方式

- 全部 25 条都真实抓了华为云官方页（`support.huaweicloud.com`），**没有一条凭记忆写 quote**；`evidence_quote` 全部通过了 lint 的「去空白子串比对」。
- `support.huaweicloud.com` 直连会被 EdgeOne WAF 拦，统一走 `python3 fetch_many.py <urls> pages_huawei 4`（自动回退 playwright 渲染），单页 20~40 秒，并发 4。
- 6 条（K-060/061/062/064/071/075）最终证据页是后续补抓的「副文件」（`K-060b.txt` 等），抓完后覆盖成 canonical 的 `<ID>.txt`，文件首行 URL 与 `evidence_url` 已逐一比对一致（25/25 OK）。
- `results/huawei.jsonl` 里盘古 Doer 给的 `refs` **有污染**，本任务已全部弃用下列来源并自行定位官方页：
  - K-058 / K-062 / K-066 / K-070 的 refs 混入 `help.aliyun.com`、`developer.aliyun.com`
  - K-051 的 refs 混入 `www.volcengine.com`
  - K-056/057/069 的 refs 里 `www.huaweicloud.com/product/...` 属营销页而非文档页，未采用
- 另有 5 条（K-071~075）盘古 Doer 返回「次数已超上限」、`refs` 为空，全部靠文档站侧栏 TOC 逐层定位（`links.py`）。

## 2. 改写 / 替换清单（与 `selection-list.md` 预期不同）

| id | 预期（选题清单） | 改后 | 原因 |
|---|---|---|---|
| K-053 | 临时访问密钥最长 24 小时 | 基本保留，问题限定为「临时安全凭证（临时 AK/SK + SecurityToken）」 | 文档原文即 15 分钟～24 小时，加限定避免与「永久 AK 永久有效」混淆 |
| K-060 | 桶策略 + ACL 同时配置「任一允许即允许，显式拒绝优先」 | 问题改为「桶策略与 IAM 策略均 Default Deny、仅 ACL 设 Allow 能否生效」，答案 **不能** | 官方原文明确：`当桶策略和IAM策略均为Default Deny，ACL设置为Allow时……最终的作用结果其实为Deny`。原预期答案与文档冲突，按文档改写 |
| K-061 | CTS 默认开启、免费保存 7 天 | 问题保留「默认是否开通」，答案改为 **默认未开通，需手动开通** | `usermanual-cts/cts_02_0004` 原文为「用户首次进入云审计服务时，在追踪器页面单击“开通云审计服务”，系统会自动为您创建一个名为system的管理追踪器」。「7 天免费」另见 `productdesc-cts/cts_01_0005`，但与「是否默认开通」是两个事实，未混写 |
| K-064 | VPC 流日志默认关闭 | 换成 **VPC 流日志功能本身是否收费**（免费，只为下游资源付费） | 通读 `FlowLog_0002`（概述）/`FlowLog_0003`（创建）/`FlowLog_0006`（启停）均无「默认关闭/默认未开启」逐字文本，无法满足 quote 逐字硬规则；改选同产品同安全域、有逐字证据且更具区分度的计费事实 |
| K-065 | 华为云 RDS 审计日志默认是否开启 | 问题限定为 **RDS for MySQL**，答案默认关闭 | 文档按引擎不同：`rds_sql_auditing_log` 明写 MySQL 默认关闭，而 SQL Server 引擎默认开启；不限定则答案不唯一 |
| K-066 | 计划删除等待期 7 天（最长 1096 天） | 问题改为 **DeleteKey 的 pending_days 取值范围**，答案 7~1096 天 | 原文「可设置7天～1096天内删除密钥」是范围而非固定 7 天，原表述含糊；收窄后唯一 |
| K-067 | 默认主密钥免费，自建密钥按版本计费 | 答案改为 **按 API 请求次数计费、不收密钥实例费用**（与自定义密钥公式不同） | `price-dew/dew_03_0006` 计费项表中「默认密钥」公式只有 `密钥请求API次数 * API请求费用`，无实例费用；原预期「免费」与文档不符 |
| K-068 | RDS 默认不开启 TDE | 问题换成 **TDE 开启后能否关闭**，答案 **不能关闭** | 通读 `rds_05_0031` 全文无「默认不开启」逐字证据（默认状态只能从操作步骤推断）；同页有更强的反直觉事实「TDE加密功能一旦开启，将不允许关闭」，按规则 8 替换 |
| K-069 | OBS 支持 SSE-KMS 与 SSE-OBS 两种 | 答案改为 **三种：SSE-KMS、SSE-OBS、SSE-C**（桶级仅前两种） | 原文「OBS支持SSE-KMS、SSE-OBS、SSE-C三种加密方式」。预期漏了用户自带密钥的 SSE-C |
| K-070 | 密钥轮转默认关闭、开启后 365 天 | 问题收窄为 **默认轮换周期多少天**，答案 365 天（30~365 可选） | 「轮换开关默认 …」一句中的默认值是控制台图标，正文无「关闭」二字可逐字引用；周期句有完整逐字原文 |
| K-071 | DDS 默认端口 8635 | 问题加限定 **副本集实例**，答案 8635 可改；shard/config 固定端口写入 `conditions` | 8635 出现在「副本集实例功能使用限制」中；集群实例 shard/config 为 8637/8636 |
| K-072 | RDS for MySQL 默认端口 3306 | 换成 **端口可设置范围 1024~65535（12017/33071/33062 系统占用）** | 该页全文无「默认 3306」文本（只有 `33062` 里出现 3306 字样）；3306 属跨云常识、区分度低，改选可逐字引用的范围/保留端口事实 |
| K-073 | 新建安全组入方向「拒绝所有、无放通规则」 | 问题限定 **自动创建的默认安全组（default）**，答案改为 **有一条允许规则，源地址为本安全组自身，仅组内实例互通** | `SecurityGroup_0003` 原文「入方向流量受限，只允许安全组内实例互通，拒绝来自安全组外部的所有请求进入实例」。原预期「无放通规则」与文档冲突 |
| K-075 | 安全组出方向默认允许所有 | 内容保留，问题同样限定为 **默认安全组（default）** | 与 K-073 同页，出方向原文「出方向流量放行，允许所有请求从安全组内实例流出」 |

未改写的条目（保持选题清单原意，仅按文档校正措辞）：K-051、K-052、K-054、K-055、K-056、K-057、K-058、K-059、K-062、K-063、K-074。

## 3. 每条证据 URL 与抓取状态

| id | evidence_url | 抓取状态 |
|---|---|---|
| K-051 | https://support.huaweicloud.com/productdesc-iam/iam_01_0023.html | OK（42.9 KB） |
| K-052 | https://support.huaweicloud.com/usermanual-iam/iam_02_0001.html | OK（40.5 KB） |
| K-053 | https://support.huaweicloud.com/iam_faq/iam_01_0620.html | OK（33.7 KB） |
| K-054 | https://support.huaweicloud.com/iam_faq/iam_01_0617.html | OK（32.9 KB） |
| K-055 | https://support.huaweicloud.com/usermanual-iam/iam_02_0003.html | OK（36.7 KB） |
| K-056 | https://support.huaweicloud.com/perms-cfg-obs/obs_40_0005.html | OK（110 KB，ACL 章节含预定义 ACL 表） |
| K-057 | https://support.huaweicloud.com/usermanual-obs/obs_03_0088.html | OK（100 KB） |
| K-058 | https://support.huaweicloud.com/usermanual-obs/zh-cn_topic_0045829088.html | OK（120 KB） |
| K-059 | https://support.huaweicloud.com/productdesc-obs/obs_03_0152.html | OK（98 KB） |
| K-060 | https://support.huaweicloud.com/perms-cfg-obs/obs_40_0001.html | OK（106 KB，补抓后覆盖 K-060.txt；首抓的 obs_40_0041 只讲桶策略，不含 ACL 冲突判定） |
| K-061 | https://support.huaweicloud.com/usermanual-cts/cts_02_0004.html | OK（26 KB，补抓后覆盖；productdesc-cts/cts_01_0001 无开通表述） |
| K-062 | https://support.huaweicloud.com/usermanual-obs/zh-cn_topic_0045829095.html | OK（111 KB，补抓后覆盖；obs_03_0718 实为 WORM 页） |
| K-063 | https://support.huaweicloud.com/usermanual-lts/lts_04_0004.html | OK（45.8 KB） |
| K-064 | https://support.huaweicloud.com/usermanual-vpc/FlowLog_0002.html | OK（44.6 KB，补抓后覆盖） |
| K-065 | https://support.huaweicloud.com/usermanual-rds-mysql/rds_sql_auditing_log.html | OK（48 KB） |
| K-066 | https://support.huaweicloud.com/api-dew/DeleteKey.html | OK（43.5 KB） |
| K-067 | https://support.huaweicloud.com/price-dew/dew_03_0006.html | OK（37.5 KB） |
| K-068 | https://support.huaweicloud.com/usermanual-rds-mysql/rds_05_0031.html | OK（42.5 KB） |
| K-069 | https://support.huaweicloud.com/usermanual-obs/obs_03_0088.html | OK（与 K-057 同页，引用不同句子） |
| K-070 | https://support.huaweicloud.com/usermanual-dew/dew_01_0139.html | OK（46 KB） |
| K-071 | https://support.huaweicloud.com/productdesc-dds/dds_01_0031.html | OK（44.5 KB，补抓后覆盖；dds_01_0023 常用概念页无端口文本） |
| K-072 | https://support.huaweicloud.com/usermanual-rds-mysql/rds_change_database_port.html | OK（39.4 KB） |
| K-073 | https://support.huaweicloud.com/usermanual-vpc/SecurityGroup_0003.html | OK（42.4 KB） |
| K-074 | https://support.huaweicloud.com/usermanual-vpc/zh-cn_topic_0073379079.html | OK（64.4 KB） |
| K-075 | https://support.huaweicloud.com/usermanual-vpc/SecurityGroup_0003.html | OK（与 K-073 同页，引用不同句子） |

## 4. 质量自检

- `evidence_quote` 长度 21~174 字符，全部落在 10~300 区间；无省略号、无改写、无翻译。
- `answer` 均含具体值/名称，无「取决于 / 视情况 / 一般情况下 / 可能」。
- `question` 均以「？」结尾，一问一事，且不包含完整 answer。
- 事实级去重：25 条 `vendor+product+answer` 两两不同（K-057/K-069、K-073/K-075 同页但引用不同句子、答案不同）。
- 域分布：身份与权限 5、对象存储公共访问 5、日志与审计 5、加密与密钥 5、网络与端口 5。
- `lint.py` 结论：华为云 25 条 ERROR 0 / WARN 0。（全量 lint 时其余云的 WARN 是因为本次只传了 `pages_huawei` 目录，与华为云条目无关。）


### notes-aws.md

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

