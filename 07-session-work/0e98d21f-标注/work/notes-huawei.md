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
