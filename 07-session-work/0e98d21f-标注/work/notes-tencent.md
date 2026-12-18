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
