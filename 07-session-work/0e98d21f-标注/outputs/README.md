# MultiCloud-CSPM-Bench 云知识 Gold Set（100 条）

## 交付物

| 文件 | 说明 |
|---|---|
| `cloud-knowledge-gold-set.csv` | **主交付**。100 条，UTF-8 with BOM，20 列（规范 §8 表头原序），Excel 可直接打开 |
| `lint-report.txt` | 机械 lint 全量输出 + 20% 抽检（实网复核）结果 |
| `selection-changes.md` | 选题目录 → 最终 100 条的改写/替换清单（含四份标注备注原文） |

配套可复现材料在本次 run 的 `work/` 下：`annotated/*.jsonl`（源数据）、`pages_<vendor>/K-xxx.txt`（每条对应的官方正文快照，首行即 evidence_url）、`results/*.jsonl`（云厂商 AI 助手的定位线索）、`lint.py` / `to_csv.py` / `verify_live.py` / `fetch_many.py`（校验与抓取脚本）。

## 分布

| vendor | 身份与权限 | 对象存储公共访问 | 日志与审计 | 加密与密钥 | 网络与端口 | 合计 |
|---|---|---|---|---|---|---|
| 阿里云 | 5 | 5 | 5 | 5 | 5 | 25 |
| 腾讯云 | 5 | 5 | 5 | 5 | 5 | 25 |
| 华为云 | 5 | 5 | 5 | 5 | 5 | 25 |
| AWS | 5 | 5 | 5 | 5 | 5 | 25 |

`fact_stability`：静态事实 78 / 可变默认值 20 / 控制台路径 2
`difficulty`（经验预判）：易 29 / 中 58 / 难 13
`wrong_answer_origin`：常识推断 55 / 他云做法 30 / 检查项 15
`conflict_type`：无 78 / 事实互斥 13 / 粒度不同 6 / 条件不同 2 / 版本不同 1

## 生成方法（可复现）

1. **选题**：4 云 × 5 域 × 5 条。优先「默认值 / 默认权限 / 归属关系 / 默认开关 / 规则匹配顺序」这类反直觉事实。
2. **定位文档**：用 `cloud-ai-cli`（阿里云 AI 助理 / 腾讯云 KiKi / 华为云盘古 Doer）取官方文档 URL 候选，再逐条抓页面确认（refs 有被污染成他云域名的，已过滤）。
3. **抓正文**：`fetch_many.py` 并发抓取。阿里云 / 腾讯云 / AWS 直接 HTTP；华为云 `support.huaweicloud.com` 有 EdgeOne WAF 挑战，自动回退 playwright 渲染。
4. **摘原文**：`evidence_quote` 从抓到的正文里逐字摘 1–2 句，不改写、不拼接、不翻译。
5. **校验**：
   - `lint.py`：规范 §7.3 全量清单（id 连续、必填非空、域名白名单、禁词、枚举、quote 长度、去重、无换行）；
   - **额外硬规则（规范未要求但必须有）**：`evidence_quote` 去掉空白后必须是该 `evidence_url` 抓取正文的子串 —— 防编造/改写原文；
   - `verify_url.py`：每条记录的 `evidence_url` 必须与其证据页快照首行 URL 完全一致（防串页）；
   - `verify_live.py`：20% 抽样重新联网抓取，确认 quote 仍逐字在线；
   - `check_answer_quote.py`：检查 answer 中的数字是否出现在 quote 里（抓「answer 说 1095、quote 却写 730」这类组合）。

## 验证结果（新鲜跑过，可复跑）

| 检查 | 结果 |
|---|---|
| `lint.py`（100 条全量） | **ERROR 0 / WARN 0** |
| quote 逐字子串校验 | 100/100 通过（每条都能在对应证据页快照中找到） |
| `verify_url.py` URL 一致性 | 100/100 一致 |
| 20% 实网抽检（20 条，4 云各 5 条，覆盖 5 域） | **20/20 通过**，quote 仍在线上页面逐字存在 |
| 分布达标 | 4 云 × 5 域 = 5/5/5/5/5，总计 100 |

## 未完成 / 局限（不虚报）

1. **未做规范 §7.2 的盲答试点**：`pilot_error_rate` 全部为 `无（待试点）`，`difficulty` 是标注时按「懂云但不懂该厂商的人答错概率」的经验预判，**不是**实测换算值。
2. **未做真人 20% 人审**：`review_status` 全部为 `linted`（机械校验通过），不是 `reviewed`。交付里以自动化抽检（实网重抓 + quote 子串比对）替代了「quote 真实性」这一项，但「question 是否有第二种合理解读」仍需人工过一遍。
3. **初版选题有 13 条预期答案被官方文档推翻**（如阿里 RAM 密码有效期 730→1095 天、腾讯 STS 7200→43200 秒、华为 CTS「默认开启」实为「默认未开通」、AWS 默认安全组「入站无规则」实为「允许本组」）。这些已按文档改正，明细见 `selection-changes.md`。这批恰恰是区分度最高的条目。
4. **9 条 answer 含 quote 之外的等价换算/示例**（如「43200 秒（12 小时）」「如 examplebucket-1250000000」）。核心结论均由 quote 逐字支撑，补充部分来自同一文档的其他段落。
5. **`wrong_answer_origin=检查项` 的 15 条**：表示该错误值常见于 CSPM 检查项文案或等保口径。其中 K-071 有仓库硬证据（`configs/rego/cspm_rules/huawei/dds.rego` 注释记录「检查项描述比对 MongoDB 默认端口 27017 属同源错误」，而华为 DDS 实际为 8635），其余为同类模式推断，未逐条审计全部检查项。
6. **20 条 `fact_stability=可变默认值`** 需随厂商改版复核；其中控制台路径类 2 条（`evidence_accessed_at` 均为 2026-10-29）。
7. **`conflict_type` 多对一处理**：安全组默认规则、对象存储默认 ACL 属「多家对一家」关系，仅主对互填 `conflict_with`，其余指向主对侧并标同类型（规范字段只能填一个 id）。

## 复跑

```bash
cd work
python3 lint.py annotated .                      # 全量机械校验
python3 verify_url.py                            # URL 与证据页一致性
python3 verify_live.py                           # 20% 实网抽检（可传指定 id）
python3 to_csv.py annotated ../outputs/cloud-knowledge-gold-set.csv
```
