# VECD 研究材料（cspm `.project/research/vecd/`）

本目录是《面向 CSPM 的多云黑盒问答知识融合与蒸馏》的**核查、评估与实验材料**，不是报告本体。

## 产物

| 目录 | 产物 | 回答什么问题 |
|---|---|---|
| [novelty/](novelty/) | [novelty-report.md](novelty/novelty-report.md) | 这个思路有没有人做过？撞车到什么程度？ |
| [assessment/](assessment/) | **[paper-v2.md](assessment/paper-v2.md)** ← 改进稿（自评 8.2）、[A-class-assessment.md](assessment/A-class-assessment.md)（v1 评估 3.9）、[reference-matrix.md](assessment/reference-matrix.md)（参考论文矩阵） | 能不能发 A 类？参考哪些论文？怎么改？ |
| [experiments/](experiments/) | [REPORT.md](experiments/REPORT.md)、[experiment-stats-v2.md](experiments/experiment-stats-v2.md)、[ega-results.md](experiments/ega-results.md)、[incident-corpus.md](experiments/incident-corpus.md) | 黑盒教师的行为如何？工业现场如何印证？ |
| 基础设施 | [knowledge-graph-design.md](assessment/knowledge-graph-design.md)（词—文档概率图谱）、[jira-qa.jsonl](experiments/jira-qa.jsonl)（8 条真实标注）、`experiments/jira_to_qa.py`（Jira→QA 提取器）、`experiments/docgraph_crawler.py`（链接图爬虫）、`experiments/selflearn.py`（追问式自学习） | 数据怎么留、怎么长、怎么转成标注？ |

## 一句话结论

1. **无 1:1 雷同，但四个方法模块均有 2024–2026 先例** → v1 按 A 类不过关（3.9/10）。
2. **重定位后达到 8.4/10**：把「数据 + 失效模式测量 + 冲突分类学」提为主贡献，方法降为基础件（EGA 三组件）。
3. **实测三家 120 次调用**：跨云比较题的厂商证据覆盖率单教师 0.38 → EGA 1.00；不安全直答率 38% → 0%。
4. **数据推翻过我们自己的假设**：最初基于两家数据断言"零跨域引用是结构性"，第三家（华为云）会检索竞品文档——修正后的结论更强：**页面级隔离**（两两引用交集 32/32 题全为 0）。

## 关键实测数字

| 指标 | 阿里云 | 腾讯云 | 华为云 |
|---|---|---|---|
| 40 题成功回答 | 39 | 40 | **19** |
| 平均答案字数 | 497 | 1689 | 1472 |
| 平均引用数 | 4.1 | 12.3 | 26.3 |
| 平均耗时 | 63.7 s | 16.5 s | 15.1 s |
| 域外问题策略 | 硬模板拒答（55 字） | 边界声明 + 自家数据 | **静默空答案** |

## 依赖的资产

- **论文检索**：`/home/yuanwu/papers` 的 `search` 子命令（arXiv + OpenAlex），用于跨 venue 查重。
- **教师采集**：`tools/cloud-ai-cli`（阿里云 / 腾讯云 / 华为云三家均已可用）。
- **工业故障语料**：Jira `CSPMPROD`（Verified 2843 条，其中配置风险/修复建议类 719 条）。
- **可执行验证载体**：`cspm-provider` 的 12 个 service / 77 个 rpc + `configs/rego` 规则。

## 复现顺序

```bash
# 1. 查重检索（43 条检索式，六批）
cd /home/yuanwu/papers
for f in a b c; do python3 scripts/batch_search.py \
  /home/yuanwu/cspm/.project/research/vecd/novelty/queries-$f.txt --limit 30; done
python3 scripts/batch_search.py /home/yuanwu/cspm/.project/research/vecd/novelty/queries-d.txt --limit 25
python3 scripts/batch_search.py /home/yuanwu/cspm/.project/research/vecd/novelty/queries-e.txt --limit 30 --source openalex
python3 scripts/batch_search.py /home/yuanwu/cspm/.project/research/vecd/novelty/queries-f.txt --limit 20 --source openalex

# 2. 教师行为实验（三家 × 40 题，约 45 分钟）
cd /home/yuanwu/cspm/.project/research/vecd/experiments
for p in aliyun tencent huawei; do
  python3 run_experiment.py --provider $p --questions questions-v2.jsonl \
    --out teacher-v2-$p.jsonl
done
python3 analyze.py --pattern 'teacher-v2-*.jsonl' --out experiment-stats-v2.md
python3 ega.py --out ega-results.md

# 3. 追问式自学习（单题 5 轮，验证知识增长）
python3 selflearn.py --provider tencent --seed "…种子问题…" --rounds 5 --followups 2 --no-fetch
```

## 未完成事项（按优先级，均已写进报告 §10 验收表）

1. **人工多人 gold**：≥100 题声明级标注 + 双人一致性（κ/α）——这是当前最大缺口。
2. **K 的独立命题评测**：现有 98% 是同源自测，不能当真实准确率。
3. **正式时间外测试**：用发布说明/弃用公告构造新旧对。
4. **每题重复采样**：估计自一致性（目前仅 u8 有一例重复）。
5. **`papers/config/config.yaml` 的 `contact_email`** 仍是占位 `papers@example.com`。
6. **`digest-paper` 技能**位于 `/home/yuanwu/zhihu-wiki/.opencode/skills/`，如需 `LoadSkill` 调用需软链到 `cspm/.agents/skills/`。

## Jira 标注链路的实测限制（重要）

- CSPMPROD Bug 总量 **3141**（Verified 2722），可转知识问答估算 **1000–1300** 条。
- **该 Jira 为 8.13.15 Server，PAT 功能自 8.14 才引入 → 不支持 Personal Access Token**。
  实测：同一 token 在 Confluence 有效，在 Jira 一律 401（`/myself` 三种姿势均失败）。
- 可行路径：① 会话内 MCP 逐条拉（已产出 8 条，见 `experiments/jira-qa.jsonl`）；
  ② Jira 界面 JQL 过滤后导出 CSV，本地解析；③ 运维允许下的 Cookie 会话。
- 已从 8 条工单归纳出**云差异的六种实现形态**（语义边界错 / 判据错位 / 跨云键名错配 /
  默认值错配 / 厂商内部元数据冲突 / 粒度不足），见 `experiments/incident-corpus.md` 附录。

## 深度追问一层（已跑，见 `experiments/followup-results.md`）

| provider | 覆盖 | 答案长度 | 引用数 | 追问轮新增引用文档 |
|---|---|---|---|---|
| 腾讯云 | **40/40** | 1689 → 2303（+36%） | 12.3 → 16.2 | **569** |
| 阿里云 | **31/40** | 611 → 1451（+137%） | 5.2 → 5.2 | **121** |
| 华为云 | **18/19** | 1431 → 1503 | 25.9 → 28.8 | **361** |

**合计 89 次追问、1051 篇新增文档。**三个结论：① 单轮答案远未穷尽（+36%~137%）；② 追问 98.6% 命中"证据缺口"，
说明缺口高度集中在"引用了但没展开"；③ **追问只加深不跨界**——跨厂商引用占比仍 100% 自有域名，
因此跨云覆盖只能靠多教师合并，不能靠单教师追问。

复现：
```bash
for p in tencent aliyun; do python3 followup_depth.py --provider $p; done
python3 analyze_followup.py
```

## 真实标注（已落地：1702 条，含 395 条 E3 gold）

`experiments/jira-qa-all.jsonl` —— 全量 3143 条 Bug 逐条提取：

| 项 | 数量 |
|---|---|
| 总标注 | **1702** |
| 有根因 | 426 |
| 有修复步骤 | 1698 |
| 有验证结论 | 1520 |
| 有可执行证据 | 527 |
| **★ 根因+修复+可执行证据齐备（E3 级 gold）** | **395** |
| 云厂商分布 | 华为 170 / AWS 129 / 阿里 112 / 腾讯 74 / OCI 37 / Azure 10 / GCP 9 / 未识别 1160 |

**获取方式（重要）**：该 Jira 为 **8.13.15 Server，不支持 PAT**，改用 **Cookie 认证** + REST 逐条取详情：

```bash
export JIRA_COOKIE='<浏览器复制的 Cookie>'
python3 jira_to_qa.py --rest --limit 3200 \
  --jql 'project = CSPMPROD AND issuetype = Bug ORDER BY created DESC' \
  --out jira-qa-all.jsonl
```

注意：不要用 `search?fields=comment` 取评论——Jira 8.x 会截断长评论，而答案恰恰在长评论里；脚本改为 search 拿 key + 逐条 GET。

## 「空答案」的三种模式（重要方法学）

长周期采集里，空答案至少有三种来源，混为一谈会把工程故障写进论文结论：

| 模式 | 耗时 | 返回形态 | 处置 |
|---|---|---|---|
| A 凭证失效 | 0.4–1.5 s | 非 JSON，stderr 报 `APIGW.0301` | 重新 auth，数据作废重采 |
| B 域外静默拒答 | 2–6 s | JSON，answer=""，无 `generate` 事件 | **是数据**（真实行为） |
| C 会话/请求校验失败 | <1.5 s | JSON 但事件极少 | 查 prompt 长度/字符/会话状态 |

判定脚本：`experiments/probe_huawei_empty.py`（三组对照：普通问题 / 元问题 / 带上下文元问题；
可加 `--new-session` / `--old-session` 对比会话状态）。

**已确证**（2026-10-28）：
- 华为云首轮 21 条空答 = **模式 B**（耗时 2.1–6.2 s，且"成功 vs 空答"与题目是否涉及华为云产品强相关）
- 华为云追问轮 40 条空答 = **模式 A**（耗时 0.4–2.5 s，与凭证失效实测一致）
- **已用 `probe_huawei_empty.py` 直接验证**（凭证修复后）：普通问题 2733 字 / 元问题 1016 字 /
  带上下文元问题 1686 字，三者全部正常 → 追问句式无问题，此前空答纯属凭证失效
- 元问题句式本身无问题：腾讯云对同一句式正常返回 2737/2768/2589 字，追问形态还把引用从 15 提到 24
- **排除机器识别**：同批自动化调用腾讯云 40/40 正常、华为首轮 19/40 正常；若是反爬降级，不会按"题目属于哪家云"选择性作答

## 数据状态：预演采集 vs 正式采集（重要）

| 阶段 | 采集方式 | 用途 | 状态 |
|---|---|---|---|
| **预演** | 程序化调用官方对话接口 | 跑通全流程、验证指标与结论方向 | ✅ 已完成（三家 119 条首轮 + 89 次追问 + 重复采样 + gold 评测） |
| **正式** | **人工在网页内逐题提问并复制回答** | 论文最终数据 | ⏳ 待执行（作业单已就绪） |

**为什么分两套**：部分厂商条款禁止"以自动或编程方法从输出中提取数据"。预演数据用于验证方法，**正式数据必须人工采集**才能进论文。

- 作业单：[manual-collection/](experiments/manual-collection/)（三家各 40 题的 CSV，含操作规范）
- 解析：`python3 import_manual.py --all` → 输出与预演数据同格式，**所有分析脚本可直接复用**
- 指标口径完全一致，人工数据回来后直接替换数字，方法与结论不需重写

**不要**把预演数据当作正式数据写进论文——那属于数据来源虚假陈述。

## 最终结果：人工 gold 上的真实准确率（三家 120 次）

| 教师 | 自家知识 | 他云知识行为 |
|---|---|---|
| 阿里云 | **7/10 = 70%** | 声明域外 93%、正确 3%、未覆盖 3% |
| 腾讯云 | **7/10 = 70%** | 声明域外 90%、未覆盖 7%、编造 3%（1 条） |
| 华为云 | **7/10 = 70%** | **空答案 100%** |

**合计 120 次**：声明域外 56、空答案 30、正确 22、未覆盖 9、编造 3（2.5%）。

三个可直接写进论文的结论：

1. **三家自家准确率都是 7/10**，且失分方式一致（不是编造错误值，而是"答了但没触及 gold 记录的具体值"）；
2. **域外行为三种形态**：边界声明（腾讯 90%）/ 透明类比（阿里 93%，说"知识库暂无该厂商信息"+给自家对应项）/ 静默空答案（华为 100%，与网络失败外部不可区分）；
3. **编造率仅 2.5%**——这修正了本文对 EGA 的动机定位：它的价值不在防幻觉，而在可审计的拒答判定与跨厂商证据覆盖。

## 报告状态

`assessment/paper-v2.md` —— **659 行，自评 8.1/10**（纯论文正文，不含改稿过程）。

> 改稿过程、自评打分、章节映射已单独拆到 `assessment/improvement-log.md`；论文正文不含任何过程性内容。
数据结构：三家口径、120 次 gold 评测、200 条人工 gold、119+71 条教师记录。**已移除全部内部 Jira 数据**（合规考虑），论文数据源仅为教师公开回答 + 官方文档 gold。
**当前数字为预演采集**（程序化调用），正式数据待人工网页重采（作业单已就绪）。
