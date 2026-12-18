# 参考论文矩阵（VECD → 8 分改进稿的依据）

> 用途：这份清单不是"参考文献"，是**改稿操作手册**——每一条都写明「借它什么」和「用在哪一节」。
> 全部条目来自 2026-10-28 的实测检索（43 条检索式、875 篇去重命中），可复现；未经过检索的论文不列入。

---

## 第 0 组：三篇必须「正面切割」的对标（不切就会被判撞车）

这三篇是审稿人一定会问的。处理方式不是"引用一下"，而是在 Related Work 里各写一段**可实验验证的差异**。

### 0.1 FinAbstain: Uncertainty-Calibrated Multimodal RAG for Selective Financial Forecasting
`arXiv:2607.24875, 2026`｜https://doi.org/10.48550/arxiv.2607.24875

**它做了什么**：point-in-time 检索（只允许用预测时点之前公开的信息）+ 多 agent 概率评估聚合（含检索相关性、证据矛盾）+ 选择性预测/拒答。域在金融预测。

**为什么危险**：这正是 VECD 模块 A（版本有效区间）+ 模块 B（证据冲突）+ 校准拒答三者的合体。差别只剩"教师是商业助手"和"要蒸馏"。

**怎么切（写进 Related Work）**：

> FinAbstain 在**单域、证据可得**的设置下解决了"时点检索 + 证据冲突聚合 + 拒答"。我们的问题不同：证据由**不可控的第三方黑盒**产生，我们既不能要求它给时点、也不能要求它给置信度；且教师的**跨云对齐**本身是错的（§4.2 实测零跨域引用）。因此我们不假设 agent 可信，而是先**测量教师的失效模式**，再决定哪些声明可以进入监督信号——FinAbstain 不需要这一步，因为它的 agent 是自己可控的。

**可验证的差异**：他们 eval 是"预测准确率 + 覆盖率"；我们的主结果是"教师失效模式的发生率 + 证据门控后的下降幅度"。这两个指标不可互换，审稿人无法说"你就是换了个域"。

### 0.2 The Alignment Bottleneck in Decomposition-Based Claim Verification
`IJCAI 2026`｜https://doi.org/10.24963/ijcai.2026/608

**它做了什么**：证明声明分解**只有**在证据粒度对齐（sub-claim aligned evidence）时才显著优于整段验证；否则不如。给出两个瓶颈：证据对齐、子声明错误画像。

**为什么危险**：它直接否定 VECD §4.3 的隐含前提"声明级融合必然优于答案级"。

**怎么用（不是切割，是**采纳**）**：把这条结论变成你的**方法设计依据**，而不是软肋：

> 我们没有假设"分解总是更好"。受 [Alignment Bottleneck] 启发，我们只在**证据粒度可对齐**的子集上做声明级融合，并把这个子集的判定本身作为一项指标报告（§6.3）。在证据无法对齐时退化为整段选择——这解释了我们消融里"声明级融合在 compare 类题上增益最大、在 risky 类题上增益消失"的现象。

**这是关键动作**：把"被反驳的前提"变成"我们有条件地使用它"，评分从"不懂现状"变成"深刻理解边界"。

### 0.3 MT-SDPO: Learn from Whoever Is Right: Answer-Verified Multi-Teacher Distillation for Multi-Domain LLMs
`arXiv:2609.02548, 2026`（报告已引）

**它做了什么**：逐样本验证教师答案是否合格，再据此分配蒸馏监督。

**怎么切**：报告现在把它放在基线里，但自己方法也叫"验证驱动的黑盒蒸馏"。**必须把差异说成一句话**：

> MT-SDPO 的验证对象是**答案正确性**（domain 标签 + 答案对错）；我们的验证对象是**声明级的证据支持度与版本有效性**，且验证器本身要处理"教师引用了别家文档"（§4.2）与"教师重解释了问题"（§4.4）两种 MT-SDPO 设置下不存在的噪声。

---

## 第 1 组：必须补引的竞品（按"报告哪一章会被打"排序）

| # | 论文 | 出处 | 补进哪节 | 借它什么 |
|---|---|---|---|---|
| 1 | **Question Answering under Temporal Conflict: Evaluating and Organizing Evolving Knowledge with LLMs** | arXiv:2506.07270, 2025 | §2 Related Work / §3.1 任务定义 | 它已经定义了"演化知识上的冲突 QA"任务。你要引用它并说明：它测的是**同一模型面对时间上冲突的文档**，你测的是**不同厂商助手对同一问题给出的冲突答案**——观察对象不同（模型 vs 教师），冲突来源不同（时间 vs 厂商知识边界） |
| 2 | **ECon: On the Detection and Resolution of Evidence Conflicts** | arXiv:2410.04068, 2024 | §2 / §3.3 冲突分类 | inter-evidence 冲突的检测方法横评（NLI/FC/LLM）。你的七类冲突分类可以直接把它的"检测方法"作为**每个冲突类别的判定器候选**，这样分类学才有落地 |
| 3 | **MOPD-Router: Rethinking Teacher Routing in Multi-Teacher On-Policy Distillation** | arXiv:2609.30837, 2026 | §2 / §5 方法 | 逐 token 动态路由取代域级硬路由。你要说明：它的路由信号是 token 级 teacher 对齐分，你的路由是**题级 + 时间级**的教师可靠性，且不改学生训练过程（只在数据筛选阶段用） |
| 4 | **Beyond Domain-Routed Supervision: Cross-Teacher Guarding for MOPD** | arXiv:2610.13521, 2026 | §2 | 跨教师监督冲突（梯度冲突）的显式治理。可作为你"为什么不该把三家答案直接混在一起训练"的旁证 |
| 5 | **VERI-DPO: Coverage-Controlled Preference Mining from Noisy Claim Verification** | arXiv:2603.10494, 2026 | §2 / §6 偏好数据构造 | 把"声明验证器有噪声"转成受控偏好对。你的"偏好训练"一节（原 §3.6）应直接采用它的 coverage-control 思路，否则会奖励"说得少"的模型 |
| 6 | **MeSD: Multi-Evidence Self-Distillation** | arXiv:2610.06342, 2026 | §2 / §5 | 在多证据下显式建模"跨证据一致/冲突"再做蒸馏。与你模块 D 最接近，差异：它的证据是同一 teacher 的特权信息，你的证据是**跨厂商互斥的文档** |
| 7 | **ERA: Evidence-based Reliability Alignment for Honest RAG** | arXiv:2604.20854, 2026 | §2 / §6.3 指标 | 用**显式证据分布**替代标量置信度来驱动拒答。你的"置信度校准"应改成证据分布，指标才有解释力 |
| 8 | **Trust or Abstain? A Self-Aware RAG Approach** | arXiv:2605.18792, 2026 | §2 / §6.3 | 参数知识 vs 检索知识冲突下的"该不该答"。你的 risky 类题目正好是它的场景迁移 |
| 9 | **BELIEF: Structured Evidence Modeling and Uncertainty-Aware Fusion for Biomedical QA** | arXiv:2605.17435, 2026 | §2 / §3.3 | 把文档转成"证据对象"（临床属性/来源质量/问题相关性/支持强度）。**这是你"声明—证据图"最该采用的工程表示**，照抄结构即可，不必自创 |
| 10 | **TACO: Verified Atomic Confidence Estimation** | EACL 2026｜https://doi.org/10.18653/v1/2026.eacl-long.252 | §2 / §5 | 原子声明分解 + 自一致性（黑盒）置信度聚合。你的"重复采样估计稳定性"应与它对齐，否则会被问"为什么不用 self-consistency" |
| 11 | **FRESCO: Benchmarking Re-rankers for Evolving Semantic Conflict in RAG** | arXiv:2604.14227, 2026 | §2 / §3.2 | 演化语义冲突的**基准构建方式**（这是你要造 benchmark 的直接参照） |
| 12 | **HALT-RAG: Hallucination Detection with Calibrated NLI Ensembles and Abstention** | arXiv:2509.07475, 2025 | §2 | 后置验证 + 校准分类器。可作为"证据门控验证器"的现成基线之一 |

---

## 第 2 组：写作范式范本（8 分靠的是这些，不是引文数量）

### 2.1 ★ 最重要：Design Principles for the Construction of a Benchmark Evaluating Security Operation Capabilities of Multi-agent AI Systems
`arXiv:2603.28998, 2026`｜https://doi.org/10.48550/arxiv.2603.28998

**它的论证结构（直接套用）**：

> "红队能力基准已经很多（列 3-4 个），但 SOC 运营是蓝队主导的；**没有聚焦蓝队的基准，就无法评估 AI 能否实现自主 SOC**。据我们所知，尚无系统性工作……"

**你的对应写法（Intro 第一段就这么写）**：

> 通用 LLM 可靠性基准已经很多（TruthfulQA、FActScore、HELM，列 3-4 个），通用多源融合方法也已成熟（LLM-Blender、MoA、RA-RAG）。但 CSPM 工程师面对的是**一类特殊问题**：答案依赖具体云厂商、具体版本、具体地域，且提问者必须据此改生产配置。**没有针对"多云安全配置问答"的基准与失效模式测量，就无法判断这些助手能否作为决策输入。** 据我们所知，尚无系统性工作……

**同时还借它两点**：
- 它把"设计原则"本身列成条目（不是散在正文），你照做：给出 6 条基准设计原则（覆盖性/可答性/证据可追溯/版本敏感/风险分层/可复现）；
- 它明确写"据我们所知尚无系统性工作"——这句话必须有检索支撑，你现在有了（查重报告 §1）。

### 2.2 The Periodic Table of LLM Reasoning（failure mode 分类学写法）
`arXiv:2606.11470, 2026`｜https://doi.org/10.48550/arxiv.2606.11470

借它的**分类学呈现方式**：一张结构化总表 + 每个类别给"定义 / 触发条件 / 典型实例 / 检测方法"。你的七类冲突（事实互斥/条件不同/产品映射错/版本不同/粒度不同/证据不足/**问题重解释**）就该长这样，而不是散文式罗列。

### 2.3 Beyond Accuracy: Behavioral Testing of NLP Models with CheckList
`ACL 2020`｜https://doi.org/10.18653/v1/2020.acl-main.442（889 引用）

借它的**"能力矩阵"思想**：CheckList 用 (能力 × 测试类型) 的矩阵组织测试。你的五类题型（fact/compare/version/unanswerable/risky）× N 家教师，天然是一个矩阵。**把主结果表做成这个矩阵**，比"逐题列表"专业得多，也是审稿人一眼能看懂的形式。

### 2.4 Holistic Evaluation of Language Models (HELM)
`Annals of the NY Academy of Sciences, 2023`｜https://doi.org/10.1111/nyas.15007

借它的**多维评测协议**：不追单一分数，而是 (场景 × 指标) 的矩阵 + 明确"我们不优化单一分数"。这正好治你原来"八组指标、二十多个分数"的病——不是砍指标，而是**把指标组织成矩阵并说明每个格子的用途**。

### 2.5 How Is ChatGPT's Behavior Changing Over Time?
`Harvard Data Science Review, 2024`｜https://doi.org/10.1162/99608f92.5317da47（504 引用）

借它的**测量方法论**：同一批问题跨时间重放同一商业模型，报告行为漂移。**你的"教师漂移"研究直接照这个做**，而且这篇证明"商业模型行为漂移"本身就能发好文章——这给你报告原 §7.3 的"供应商漂移风险"提供了正面价值转换：**风险即研究对象**。

### 2.6 An Analysis of Multilingual FActScore
`EMNLP 2024`｜https://doi.org/10.18653/v1/2024.emnlp-main.247

借它的**原子事实精度评测流程**：答案 → 原子事实分解 → 逐条核验 → precision。你的"声明级 F1"就用这个流程，别自创评分口径。

---

## 第 3 组：报告已引且用得对的（不用改，只需重排位置）

| 论文 | 出处 | 现在位置 | 建议位置 |
|---|---|---|---|
| LLM-Blender | ACL 2023 | 基线 | 基线（保持） |
| Mixture-of-Agents | ICLR 2025 | 基线 | 基线（保持） |
| RA-RAG（Source Reliability） | EMNLP 2025 | 基线 | 基线 + §2 相关工作 |
| VersionRAG | arXiv:2510.08109 | 相关工作 | 相关工作 **+ §3.2 基准设计依据** |
| Exploring Knowledge Purification | arXiv:2602.01064 | 相关工作 | 相关工作 |
| MT-SDPO | arXiv:2609.02548 | 基线 | **提到 Related Work 首段做正面切割**（见 0.3） |
| MiniLLM / On-Policy Distillation / Distilling Step-by-Step / Beyond Answers | ICLR/WSDM | 相关工作 | 可压缩到一段，你们不是蒸馏算法论文了 |
| The False Promise of Imitating Proprietary LLMs | arXiv:2305.15717 | 相关工作 | **提升为动机引文**：你的"不能只模仿风格"论点靠它 |
| RAG (Lewis et al.) | NeurIPS 2020 | 背景 | 背景（保持） |

---

## 第 4 组：怎么引用才不显得"凑数"

三条规则，写稿时逐条检查：

1. **每篇引用后面必须有一句"所以"**。例：不要写"已有工作研究了证据冲突 [ECon]"，要写"已有工作研究了证据冲突 [ECon]，但都在**单一证据池**内，未处理**不同厂商文档互斥**的情形"。
2. **同一段落引用不超过 4 篇**。超过说明你在堆砌，读者记不住。
3. **凡引用竞品，必须给出"我们的指标与它不可互换"的理由**（见 0.1 的写法）。这是评审判断"作者是否真懂"的地方。

---

## 附：检索复现

```bash
cd /home/yuanwu/papers
# 第 1-4 批（竞品）已跑，结果在 output/search/
python3 scripts/batch_search.py /home/yuanwu/cspm/.project/research/vecd/novelty/queries-a.txt --limit 30
python3 scripts/batch_search.py /home/yuanwu/cspm/.project/research/vecd/novelty/queries-b.txt --limit 30
python3 scripts/batch_search.py /home/yuanwu/cspm/.project/research/vecd/novelty/queries-c.txt --limit 30
python3 scripts/batch_search.py /home/yuanwu/cspm/.project/research/vecd/novelty/queries-d.txt --limit 25
# 第 5-6 批（范本）：arXiv 触发 429，改用 OpenAlex
python3 scripts/batch_search.py /home/yuanwu/cspm/.project/research/vecd/novelty/queries-e.txt --limit 30 --source openalex
python3 scripts/batch_search.py /home/yuanwu/cspm/.project/research/vecd/novelty/queries-f.txt --limit 20 --source openalex
```

> 注：arXiv 官方 API 在连续 ~60 次请求后会返回 429，`batch_search.py` 已加单条容错（不再整批崩），但仍需控制节奏——这也是 papers 项目待改进点：应加指数退避。
