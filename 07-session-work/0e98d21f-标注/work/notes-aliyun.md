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
