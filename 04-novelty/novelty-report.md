# VECD 报告查重（Novelty Check）报告

> 对象：《面向 CSPM 的多云黑盒问答知识融合与蒸馏》（VECD，v1.0，2026-10-28）
> 方法：用新建的 `papers search` 检索能力（arXiv 官方 API + OpenAlex 开放 API）做多轮关键词检索，人工逐篇读摘要比对贡献点
> 检索日期：2026-10-28
> 检索规模：21 条检索式，去重后 525 篇命中，概念覆盖 ≥4 的候选 23 篇
> 检索原始产物：`/home/yuanwu/papers/output/search/`（每条 query 一份 json + md）

---

## 0. 结论先行

**判定：不是 1:1 撞车，但"方法新颖性"不成立——按 A 类标准属于"不过关"。**

| 报告声称的贡献 | 查重结论 | 关键先例 |
|---|---|---|
| 任务：跨云跨版本条件化 CSPM 问答 | **部分空白**（CSPM 域的问答基准未见） | 但"时间/版本冲突 QA"任务已被定义 |
| 数据：MultiCloud-CSPM-Bench | **空白**（未检出同类基准） | 无直接先例 |
| 方法 A：版本化跨云能力图谱 | **组件已有** | VersionRAG、FRESCO、Temporal Conflict QA |
| 方法 B：原子声明—证据图 + 冲突类型 | **明确撞车** | ECon、IJCAI 2026 Alignment Bottleneck、BELIEF |
| 方法 C：上下文相关时变教师可靠性 | **明确撞车** | MOPD-Router、Road MOPD、TACO |
| 方法 D：验证驱动的黑盒蒸馏 | **明确撞车** | MT-SDPO（报告已引）、VERI-DPO、MeSD |
| 评测：校准/拒答/风险-覆盖 | **已有大量先例** | ERA、Trust or Abstain、HALT-RAG、FinAbstain |

一句话：**报告的四个模块在 2024–2026 年已被逐个做掉，其中最危险的 FinAbstain（2026）已经把"点时间检索 + 证据冲突 + 多 agent 概率聚合 + 选择性预测"拼成了一个完整系统**（域在金融而非云安全）。报告把这些模块"组合"起来作为创新，在 A 类评审里会被直接判为"系统集成"。

---

## 1. 检索方法与规模

### 1.1 为什么不是只搜 arXiv

papers 项目原有的抓取能力只覆盖"当日新论文"，无法回答"这个思路有没有人做过"。因此本次先给 papers 增加了检索模式（`python3 -m src search`）：

- **arXiv 官方 API**：短语检索，无命中降级为分词 AND（长 query 短语检索常为 0 结果）；
- **OpenAlex 开放 API**：补 arXiv 覆盖不到的 ACL／NeurIPS／CCS／IJCAI／EACL 正式论文，并提供 venue 与被引数。

相关性打分是 idf 加权词袋余弦，**只用于排序初筛**；本次所有判定均来自逐篇读摘要，未采信分数。

### 1.2 检索式设计（21 条，四批）

设计原则：不是搜"VECD"这几个字（没人会这么写），而是把报告 §6.4 声称的创新点**拆成可被前人用过的表述**，逐条扫。

| 批次 | 覆盖意图 | 条数 | 文件 |
|---|---|---|---|
| A | 版本化 RAG／声明级证据融合／多教师蒸馏冲突／答案验证蒸馏／时变可靠性／来源可靠性 RAG／LLM 集成融合 | 7 | `novelty/queries-a.txt` |
| B | 层次多 agent 聚合／原子声明抽取验证／CSPM 问答／时间漂移过期知识／校准拒答／跨云能力图谱／黑盒商业助手蒸馏 | 7 | `novelty/queries-b.txt` |
| C | 定向复核：证据约束黑盒蒸馏／声明级冲突解决／专有 API 蒸馏／演化知识基准／云文档版本 QA／教师可靠性／多源证据聚合 | 7 | `novelty/queries-c.txt` |
| D | 数据集层复核：云安全 LLM 基准／声明验证蒸馏／多云文档冲突基准／商业助手答案聚合 | 4 | `novelty/queries-d.txt` |

### 1.3 命中与筛选

- 去重后 525 篇（跨源按归一化标题去重，同标题保留被引高者）；
- 用 12 组概念模式（多教师／蒸馏／黑盒／声明级／证据约束／版本时间／冲突／可靠性路由／融合／云安全／拒答／RAG）做覆盖度分档，≥4 组命中者 23 篇进入人工比对；
- 人工比对读的是标题 + 摘要全文，不看分数。

**局限（必须声明）**：词袋检索会漏掉换了一套术语的同类工作（例如把"声明"叫"proposition"、把"证据约束"叫"attributable generation"）。本报告结论的可靠区间是"**这些工作确实存在且报告未引**"，不能反推"除此之外再无同类"。

---

## 2. 雷同判定矩阵

分级口径：

- **A 级（直接撞车）**：方法骨架相同，只换域／换数据；
- **B 级（主要贡献重叠）**：报告的某个 RQ 假设已被系统验证过；
- **C 级（组件重叠）**：单个模块有等价工作，但未被组装成同一系统；
- **D 级（仅动机重叠）**：只是问题背景相似。

| # | 论文 | venue / 年份 | 级别 | 撞的是报告的哪一条 |
|---|---|---|---|---|
| 1 | **FinAbstain: Uncertainty-Calibrated Multimodal RAG for Selective Financial Forecasting | arXiv 2026 | **A** | 整体骨架：point-in-time 检索（=版本有效区间）＋多 agent 概率聚合＋证据矛盾＋选择性预测/拒答。报告模块 A+B+C+校准拒答的组合已被拼过，只差蒸馏与云域 |
| 2 | **Question Answering under Temporal Conflict: Evaluating and Organizing Evolving Knowledge with LLMs | arXiv 2025 | **B** | RQ2/H2：演化文档上的时间冲突建模与组织。报告把"版本冲突"当核心新问题，这篇已形式化并做了数据集 |
| 3 | **ECon: On the Detection and Resolution of Evidence Conflicts | arXiv 2024 | **B** | 模块 B：inter-evidence 冲突检测（NLI/FC/LLM 三类方法横评）＋冲突解决行为分析 |
| 4 | **The Alignment Bottleneck in Decomposition-Based Claim Verification | IJCAI 2026 | **B** | 模块 B：声明分解＋时序受限证据对齐，并给出"分解何时才有效"的边界条件 |
| 5 | **MT-SDPO: Learn from Whoever Is Right: Answer-Verified Multi-Teacher Distillation | arXiv 2026（报告已引） | **B** | RQ4/H4：逐样本验证教师答案合格性再做多教师蒸馏——报告自己承认这是"最新强相关基线" |
| 6 | **MOPD-Router: Rethinking Teacher Routing in Multi-Teacher On-Policy Distillation | arXiv 2026 | **B** | 模块 C：不做域级硬路由，改为逐 token 动态路由＋打分，直接对应"上下文相关可靠性路由" |
| 7 | **Beyond Domain-Routed Supervision: Cross-Teacher Guarding for MOPD | arXiv 2026 | **B** | 模块 C：跨教师门控抑制教师间梯度/风格冲突 |
| 8 | **MeSD: Multi-Evidence Self-Distillation | arXiv 2026 | **C+** | 模块 D：多证据下的"跨证据一致性与冲突"显式建模后再做蒸馏 |
| 9 | **VERI-DPO: Coverage-Controlled Preference Mining from Noisy Claim Verification | arXiv 2026 | **B** | 模块 D：把"声明级验证器有噪声"这件事转成受控偏好对——正是报告"纠错蒸馏+证据门控"的等价物 |
| 10 | **ERA: Evidence-based Reliability Alignment for Honest RAG | arXiv 2026 | **C** | 校准：把标量置信度换成显式证据分布以驱动拒答 |
| 11 | **Trust or Abstain? A Self-Aware RAG Approach | arXiv 2026 | **C** | 校准：参数知识 vs 检索知识冲突下的"该不该答"判定 |
| 12 | **BELIEF: Structured Evidence Modeling and Uncertainty-Aware Fusion | arXiv 2026 | **C** | 模块 B：证据对象化（来源质量/相关性/支持强度）＋不确定性融合 |
| 13 | **TACO: Verified Atomic Confidence Estimation | EACL 2026 | **C** | 模块 B/D：原子声明分解＋自一致性（黑盒）置信度聚合 |
| 14 | **VersionRAG: Version-Aware RAG for Evolving Documents | arXiv 2025（报告已引） | **C** | 模块 A：版本维度检索（报告已正确引用） |
| 15 | **FRESCO: Benchmarking Re-rankers for Evolving Semantic Conflict in RAG | arXiv 2026 | **C** | 模块 A/B：演化语义冲突的重排基准 |
| 16 | **LLM-Blender / Mixture-of-Agents / RA-RAG | ACL 2023 / ICLR 2025 / EMNLP 2025（均已引） | **C** | 答案级融合与来源可靠性加权（报告已正确列为基线） |
| 17 | **Exploring Knowledge Purification in Multi-Teacher KD | arXiv 2026（已引） | **C** | 多教师知识冲突与净化 |
| 18 | Quantifying Truthfulness: Atomic Claim-Based Misinformation Detection | Mathematics 2025 | **C** | 模块 B：原子声明＋来源可信度＋证据频次的概率化判定 |
| 19 | HALT-RAG: Hallucination Detection with Calibrated NLI Ensembles | arXiv 2025 | **D** | 后置验证＋校准分类器（跨域） |
| 20 | AMMKD / LS-MOPD / Video-MOPD | 2025–2026 | **D** | 多教师蒸馏的域内变体，说明该范式已高度成熟 |
| 21 | CSPM- Cloud Security Posture Management | 2025 | **D** | CSPM 域综述性材料，非问答基准 |

---

## 3. 逐条判据（对报告的四个 RQ）

### RQ1「多教师是否比单教师和文档 RAG 有真实增益」

**已被系统研究过。** 报告把它当开放问题，但 2025–2026 年的多教师蒸馏系列（#5–#9、#17、#20）已经把"教师互补性是否带来增益"作为标准实验配置，且报告自己引用的 [3] 明确给出"教师增多可能引入知识冲突"的结论。

**判据**：这条作为 RQ 仍可写，但不能作为"首次提出"；必须改成"在多云异构教师条件下，增益边界在哪里"。

### RQ2「如何表示跨云答案冲突」

**核心撞车区。** #2（Temporal Conflict QA）已经建了演化知识上的冲突数据集与组织方法；#3（ECon）定义了 inter-evidence conflict 的检测与解决；#4（IJCAI 2026）证明"声明分解只有在证据粒度对齐时才有效"——这条直接**削弱**报告"声明级融合必然优于答案级"的隐含前提；#12（BELIEF）已把证据做成带质量的显式对象。

**判据**：报告 §4.3 说"与答案级融合相比，声明图允许保留正确声明、剔除错误声明"，这个论断在 #4 的结论下**未必成立**，需要在多云文档上重新验证，否则属于未加论证的假设。

### RQ3「固定教师权重是否足够」

**明确撞车。** #6（MOPD-Router）已经用逐 token 动态路由取代域级固定路由；#7（Road MOPD）处理跨教师监督冲突；#13（TACO）用自一致性做黑盒置信度聚合。报告 §4.4 的 ρ_v 分层贝塔—伯努利建模在方法上更细，但"动态优于静态"这个结论已被先验验证，不再是新发现。

**判据**：可保留为工程选择，不能作为创新点；若要做理论命题 P2（动态路由优于静态权重的遗憾界），必须与 #6 明确区分（他们无标签、逐 token；报告是上下文+时间的教师级可靠性）。

### RQ4「蒸馏应学习答案还是决策」

**部分撞车。** #5（MT-SDPO，已引）做"逐样本验证教师答案合格性"；#9（VERI-DPO）做"噪声声明验证→覆盖度受控偏好对"；#8（MeSD）做"多证据一致/冲突建模后蒸馏"。报告的五项联合损失（answer/evidence/conflict/calibration/temporal）是把这些拆开的东西重新拼起来，若无消融证明"联合训练有交互增益"，就是组合而非新方法。

**判据**：这是报告**唯一还有空间**的方向，但必须做成"证明联合训练存在超加性（super-additive）增益"，否则无法与 #8/#9 区分。

---

## 4. 报告的引用完整性问题

报告 §5.2 把 LLM-Blender／MoA／RA-RAG／MT-SDPO／知识净化都列了基线，这一部分做得**扎实且诚实**（明确写了"不能被包装成本项目的新贡献"）。但漏引以下 2025–2026 年的直接相关工作，A 类评审会直接点出来：

**必须补引（缺了会被质疑"不了解现状"）：**

1. Question Answering under Temporal Conflict (arXiv:2506.07270, 2025) — 时间冲突 QA
2. ECon: Detection and Resolution of Evidence Conflicts (arXiv:2410.04068, 2024)
3. The Alignment Bottleneck in Decomposition-Based Claim Verification (IJCAI 2026)
4. MOPD-Router (arXiv:2609.30837, 2026) — 教师动态路由
5. Beyond Domain-Routed Supervision / Road MOPD (arXiv:2610.13521, 2026)
6. VERI-DPO / Coverage-Controlled Preference Mining (arXiv:2603.10494, 2026)
7. MeSD: Multi-Evidence Self-Distillation (arXiv:2610.06342, 2026)
8. ERA: Evidence-based Reliability Alignment (arXiv:2604.20854, 2026)
9. Trust or Abstain? A Self-Aware RAG Approach (arXiv:2605.18792, 2026)
10. FinAbstain (arXiv:2607.24875, 2026) — **最危险的一篇，必须点明差异**
11. BELIEF (arXiv:2605.17435, 2026) / TACO (EACL 2026) / FRESCO (arXiv:2604.14227, 2026)

**报告参考文献里需要核实的条目**：[3] arXiv:2602.01064、[4] arXiv:2609.02548 的编号与标题在检索中均能对上（`output/search/2026-10-28-answer-verified-multi-teacher-distillati.json` 中 MT-SDPO 标题精确匹配），说明报告作者对这两个方向是读过的；问题不在"不知道"，而在"知道却没把差异写到足以过关的程度"。

---

## 5. 对"是否雷同"的最终判定

### 5.1 判定依据

A 类（CCF-A）评审对"系统集成型"论文的典型拒稿理由是：**每个组件都有先例，组合本身没有产生新的科学结论**。本次检索给出的证据正好命中这一条：

- 报告四个模块的**每一个**都能找到 ≤2 年内的等价工作（见矩阵 #2–#13）；
- 已存在把其中三个以上模块组装成完整系统的先例（#1 FinAbstain）；
- 报告自己的 §6.4 已经写了"哪些不能写成创新"，说明作者对风险有认知，但**列出的替代写法仍然停留在"加定语"层面**（"动态多云场景下的声明级、证据约束与时变黑盒专家建模"），没有给出可证伪的差异化命题。

### 5.2 判定

| 维度 | 结论 |
|---|---|
| 是否 1:1 雷同（同一系统同一域） | **否**。未检出"多云厂商助手 + 声明级 + 版本约束 + 蒸馏"的完整重复 |
| 方法新颖性是否足够 | **不足**。四个模块均被先验覆盖，组合缺乏交互增益论证 |
| 数据集贡献是否成立 | **成立**。未检出多云 CSPM 问答基准，这是报告最实的资产 |
| 按 A 类能否通过 | **当前状态不能**。会被判"incremental system paper" |
| 是否需要重写定位 | **需要**，且重写方向见 `../assessment/A-class-assessment.md` |

### 5.3 三条改进意见（摘要，完整版见评估报告）

1. **把"数据 + 现象发现"提为第一贡献，方法降为第二贡献**。A 类接受"新任务+新数据+反直觉发现"的论文（如 #2、#4 的路线），这条路比"再提一个融合框架"更容易过。
2. **必须正面对标 FinAbstain**。报告要在 Related Work 里用一段明确写出"我们与 FinAbstain 的三点差异"，且差异必须是可实验验证的（教师是黑盒商业助手 / 版本演化 / 蒸馏到本地学生），不能是"我们的域是云"。
3. **砍掉无法自证的模块**。跨云能力图谱、五项联合损失这类"看起来完整"的设计，在没有消融证据前是负资产——A 类评审会把它们当作"未验证的复杂度"。

---

## 6. 复现方式

```bash
# 单条检索
cd /home/yuanwu/papers
python3 -m src search "version aware retrieval augmented generation evolving documents" --limit 30

# 批量检索（本次四批）
python3 scripts/batch_search.py /home/yuanwu/cspm/.project/research/vecd/novelty/queries-a.txt --limit 30
python3 scripts/batch_search.py /home/yuanwu/cspm/.project/research/vecd/novelty/queries-b.txt --limit 30
python3 scripts/batch_search.py /home/yuanwu/cspm/.project/research/vecd/novelty/queries-c.txt --limit 30
python3 scripts/batch_search.py /home/yuanwu/cspm/.project/research/vecd/novelty/queries-d.txt --limit 25
```

候选池聚合（概念覆盖度分档）：`.agents/runs/<run>/work/build_candidates.py`，本次产出 23 篇候选。

**注意**：`config/config.yaml` 的 `contact_email` 仍是占位 `papers@example.com`，OpenAlex polite pool 与 arXiv UA 都要求真实邮箱——正式对外检索前必须替换。
