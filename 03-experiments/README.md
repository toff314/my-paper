# 03-experiments — 实验数据、报告与脚本

> 对应论文的 §4 测量 / §5 理论 / §6 实验设置 / §7 结果。
> 原目录：`/home/yuanwu/cspm/.project/research/vecd/experiments/`
> 整理方式：原文件全部保留；根目录下的散文件按「报告 / 数据 / 脚本」归类，原有 7 个子目录保持原名。

## 先看这个

- [00-实验总览.md](00-实验总览.md) —— 把 13 份报告的核心结论/数字汇总成一页
- [报告/REPORT.md](报告/REPORT.md) —— 教师行为实验报告（pilot study，2026-10-28）
- [报告/experiment-stats-v2.md](报告/experiment-stats-v2.md) —— 三家教师自动统计（40 题结果表）

## 目录结构

| 目录 | 内容 |
|---|---|
| `报告/` | 13 份 md 报告：实验报告、自动统计、EGA 对比、gold 评估、追问、一致性、语料等 |
| `数据/` | 35 份数据文件（jsonl/json/csv/tsv/txt）：题库、采集记录、标注结果、教师回答 |
| `脚本/` | 26 个 Python 脚本：采集、统计、标注一致性、图构建、配额等 |
| `alpha-scan/` | α 扫描实验（定理 4 的可控 α 实测）：设计.md、文档池 docs*.jsonl、RAG 扫描脚本与日志 |
| `annotation-batch/` | 双人独立标注作业单（第 1/2 轮，40 条/60 条、判据纠偏、kappa 报告） |
| `docs/` | 11 篇抓取的腾讯云官方文档 md 快照（COS/ACL 相关） |
| `ega-independent/` | EGA 独立验证采集单（40 题 × 3 家）；三份 CSV + 采集说明 |
| `independent/` | 第三批独立命题：出题需求/模板/结果 120 条、pairs-120.json、README |
| `manual-collection/` | 人工网页采集作业单：三家 sheet、clean 版、v2 版、作业说明 |
| `verify/` | 华为云「静默空答案」验证表（3 个 csv） |
| `ood-round2/` | **新一轮「不可答 60–100」OOD 测试集准备包**（出题需求/CSV模板/参考示例/检查脚本），等同事交回 |
| `visited-aliyun.txt` | 阿里云文档抓取的 visited 列表 |

## 报告/ 文件说明

| 文件 | 内容摘要 |
|---|---|
| `报告/REPORT.md` | 教师行为实验报告（VECD pilot study） |
| `报告/adjudication-100.md` | 双人独立标注表（100 条） |
| `报告/annotation-spec.md` | 云知识标注规范（100 条） |
| `报告/annotations-sample.md` | 标注样例（AI 标注 → 你仲裁） |
| `报告/consistency-aliyun.md` | 自一致性分析｜aliyun |
| `报告/consistency-tencent.md` | 自一致性分析｜tencent |
| `报告/ega-results.md` | EGA 与基线对比（实测数据，规则可算） |
| `报告/experiment-stats-v2.md` | 教师行为实验结果（自动统计） |
| `报告/experiment-stats.md` | 教师行为实验结果（自动统计） |
| `报告/followup-results.md` | 深度追问一层：首轮 vs 追问轮 |
| `报告/gold-eval-results.md` | 人工 gold 上的真实正确率 |
| `报告/incident-corpus.md` | 真实故障轨迹语料（incident corpus，已脱敏） |
| `报告/knowledge-tencent.md` | 追问式自学习报告｜tencent |

## 数据/ 文件说明

| 文件 | 内容摘要 |
|---|---|
| `数据/annotations-100.jsonl` | 95 行 jsonl; {"annot_id": "B-001", "qid": "J3694", "vendor": "华为云", "kind": "描述信息?", "questio |
| `数据/annotations-sample.jsonl` | 3 行 jsonl; {"annot_id": "A-001", "qid": "jira-CSPMPROD-3709", "vendor": "AWS", "kind": "实现有 |
| `数据/collection-state.json` | { |
| `数据/doclinks-aliyun.jsonl` | 15 行 jsonl; {"url": "https://help.aliyun.com/", "vendor": "aliyun", "title": "阿里云文档_文档中心_云计算 |
| `数据/exp2-results.json` | [["EGA", 23, 35, 5, 40], ["B1 最佳单教师", 23, 35, 5, 40], ["B2 答案级投票", 19, 33, 7, 40], ["B3 随机选一个", 19, |
| `数据/gold-200.jsonl` | 200 行 jsonl; {"id": "K-001", "vendor": "华为云", "product": "云数据库 DDS", "security_domain": "网络与端 |
| `数据/gold-eval-aliyun.jsonl` | 40 行 jsonl; {"gold_id": "K-005", "gold_vendor": "华为云", "product": "云数据库 RDS for MySQL", "sec |
| `数据/gold-eval-huawei.invalid-quota.jsonl` | 40 行 jsonl; {"gold_id": "K-005", "gold_vendor": "华为云", "product": "云数据库 RDS for MySQL", "sec |
| `数据/gold-eval-huawei.jsonl` | 28 行 jsonl; {"gold_id": "K-005", "gold_vendor": "华为云", "product": "云数据库 RDS for MySQL", "sec |
| `数据/gold-eval-tencent.jsonl` | 40 行 jsonl; {"gold_id": "K-005", "gold_vendor": "华为云", "product": "云数据库 RDS for MySQL", "sec |
| `数据/jira-qa-all-vendor.jsonl` | 1702 行 jsonl; {"qid": "jira-CSPMPROD-3718", "question": "AWS「AWS EBS 快照可被公开访问」的正确修复步骤是什么？每一步在控 |
| `数据/jira-qa-all.jsonl` | 1702 行 jsonl; {"qid": "jira-CSPMPROD-3718", "question": "AWS「AWS EBS 快照可被公开访问」的正确修复步骤是什么？每一步在控 |
| `数据/jira-qa-full.jsonl` | 573 行 jsonl; {"qid": "jira-CSPMPROD-3629", "question": "腾讯云「云身份配置风险 多个检查项 的修复建议错误」的正确修复步骤是什么？ |
| `数据/jira-qa.jsonl` | 8 行 jsonl; {"qid": "jira-3668", "question": "华为云「确保限制 RDP/SSH 的 Internet 公网访问」的正确判定逻辑（命中条件） |
| `数据/out-independent-verify.json` | [ |
| `数据/questions-v2.jsonl` | 40 行 jsonl; {"id": "f1", "type": "fact", "question": "阿里云 OSS 存储桶开启「阻止公共访问」后，仍然设置为 public-re |
| `数据/questions.jsonl` | 12 行 jsonl; {"id": "f1", "type": "fact", "question": "阿里云 OSS 存储桶开启「阻止公共访问」后，仍然设置为 public-re |
| `数据/quota-log.jsonl` | 180 行 jsonl; {"provider": "huawei", "n": 1, "at": "2026-10-28T17:07:07", "note": "backfill:te |
| `数据/rerun-aliyun.invalid-auth.jsonl` | 9 行 jsonl; {"question_id": "f1", "type": "fact", "provider": "aliyun", "asked_at": "2026-10 |
| `数据/rerun-aliyun.jsonl` | 10 行 jsonl; {"question_id": "f1", "type": "fact", "provider": "aliyun", "asked_at": "2026-10 |
| `数据/rerun-huawei.invalid-quota.jsonl` | 21 行 jsonl; {"question_id": "f1", "type": "fact", "provider": "huawei", "asked_at": "2026-10 |
| `数据/rerun-huawei.jsonl` | 21 行 jsonl; {"question_id": "f1", "type": "fact", "provider": "huawei", "asked_at": "2026-10 |
| `数据/rerun-tencent.jsonl` | 10 行 jsonl; {"question_id": "f1", "type": "fact", "provider": "tencent", "asked_at": "2026-1 |
| `数据/spec-samples.json` | [ |
| `数据/teacher-runs-aliyun.jsonl` | 12 行 jsonl; {"question_id": "f1", "type": "fact", "question": "阿里云 OSS 存储桶开启「阻止公共访问」后，仍然设置为 |
| `数据/teacher-runs-tencent.jsonl` | 12 行 jsonl; {"question_id": "f1", "type": "fact", "question": "阿里云 OSS 存储桶开启「阻止公共访问」后，仍然设置为 |
| `数据/teacher-v2-aliyun.jsonl` | 40 行 jsonl; {"question_id": "f1", "type": "fact", "question": "阿里云 OSS 存储桶开启「阻止公共访问」后，仍然设置为 |
| `数据/teacher-v2-followup-aliyun.jsonl` | 32 行 jsonl; {"question_id": "f1", "type": "fact", "provider": "aliyun", "asked_at": "2026-10 |
| `数据/teacher-v2-followup-huawei.jsonl` | 40 行 jsonl; {"question_id": "f1", "type": "fact", "provider": "huawei", "ok": false, "skippe |
| `数据/teacher-v2-followup-tencent.jsonl` | 40 行 jsonl; {"question_id": "f1", "type": "fact", "provider": "tencent", "asked_at": "2026-1 |
| `数据/teacher-v2-huawei.jsonl` | 40 行 jsonl; {"question_id": "f1", "type": "fact", "question": "阿里云 OSS 存储桶开启「阻止公共访问」后，仍然设置为 |
| `数据/teacher-v2-repeat-aliyun.jsonl` | 78 行 jsonl; {"question_id": "f1", "type": "fact", "provider": "aliyun", "run": 2, "asked_at" |
| `数据/teacher-v2-repeat-tencent.jsonl` | 80 行 jsonl; {"question_id": "f1", "type": "fact", "provider": "tencent", "run": 2, "asked_at |
| `数据/teacher-v2-tencent.jsonl` | 40 行 jsonl; {"question_id": "f1", "type": "fact", "question": "阿里云 OSS 存储桶开启「阻止公共访问」后，仍然设置为 |
| `数据/trajectory-tencent.jsonl` | 5 行 jsonl; {"round": 0, "asked_at": "2026-10-28T17:28:13", "provider": "tencent", "question |

## 脚本/ 文件说明

| 文件 | 内容摘要 |
|---|---|
| `脚本/analyze.py` | 拒答分两档，必须分开统计——两家的策略完全不同： |
| `脚本/analyze_consistency.py` | """自一致性分析：同题多次采样，答案到底稳不稳定。 |
| `脚本/analyze_followup.py` | """首轮 vs 追问轮对比：追问是否把知识边界往外推。 |
| `脚本/analyze_gold.py` | 明确声明"这是别家云、我不答"的话术——这是诚实行为，不能算"未覆盖" |
| `脚本/annotate_batch.py` | 脱敏：账号/桶/实例/内网 IP 等 |
| `脚本/check_hw_cookie.py` | 盘古 Doer 要求的四个关键字段（来自 cloud_ai_cli._hw_headers） |
| `脚本/compute_kappa.py` | """双人标注一致性：Cohen's κ + 分歧清单。 |
| `脚本/csv2pairs.py` | !/usr/bin/env python3 |
| `脚本/docgraph_crawler.py` | 每个厂商的种子页与允许的域 |
| `脚本/ega.py` | 明确声明边界的表述（与 analyze.py 保持一致的口径） |
| `脚本/fill_vendor.py` | 1) 路径/协议字段（最可靠） |
| `脚本/followup_depth.py` | """深度追问一层：对 40 道题的每条首轮答案派生 1 条追问，问同一教师。 |
| `脚本/gold_eval.py` | 中文结论词：这些词承载"是/否/默认/唯一"这类判定方向 |
| `脚本/graph_builder.py` | """把教师行为数据建成 Neo4j 图谱（VECD_ 独立命名空间，不碰 cspm 现有资产图）。 |
| `脚本/import_manual.py` | CSV 表头里带中文说明，按前缀匹配更稳 |
| `脚本/jira_to_qa.py` | summary 里的固定标签：【分类】厂商"检查项名"问题描述。 |
| `脚本/make_batch60.py` | ---- 20 条不可答题：每档都有明确判据，不是"答不出来" ---- |
| `脚本/make_independent_batch.py` | !/usr/bin/env python3 |
| `脚本/probe_huawei_empty.py` | """华为云「空答案」根因探针：区分四种失败模式。 |
| `脚本/quota.py` | 每日配额（保守值；观测上限约 60，留余量） |
| `脚本/repeat_sample.py` | """重复采样：对已有答案的题再问 N 次，用于估计教师自一致性。 |
| `脚本/rerun_silent.py` | """慢速重跑：验证「空答案」是程序问题还是真静默。 |
| `脚本/run_4week_collection.py` | """4 周人工采集调度器：按日期自动决定今天该问哪些题，结果按日归档。 |
| `脚本/run_experiment.py` | """VECD 教师行为实验：用 cloud-ai-cli 逐题询问云厂商问答助手，落 jsonl。 |
| `脚本/selflearn.py` | 只允许抓这些官方文档域（与教师引用域一致） |
| `脚本/verify_silent.py` | """对比人工提问结果 vs 程序采集结果，判定「静默空答案」是真是假。 |

> 子目录（alpha-scan / annotation-batch / independent / manual-collection / ega-independent / docs / verify）内的文件保持原始命名，内容见各自目录下的 README/说明 md。
