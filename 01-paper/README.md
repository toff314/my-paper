# 01-paper — 论文稿与评估

> 论文：**面向多云安全问题的商业云助手失效模式：测量、基准与证据门控**
> （MultiCloud-CSPM-Bench）
> 投稿目标：ACL 长文（单篇，正文 8 页 + 附录）
> 原目录：`/home/yuanwu/cspm/.project/research/vecd/assessment/`

## 目录

| 子目录 | 内容 |
|---|---|
| `投稿稿-v6/` | **当前主稿（2026-12-23）**：v4 诚实边界 + v5 局部修正整合：`paper-v6-acl.md/pdf`、`paper-v6-appendix.md` |
| `投稿稿-v5/` | **当前主稿（2026-12-23）**：主张收缩 + 口径统一 + 选择性表述；`paper-v5-acl.md/pdf`、`paper-v5-appendix.md`、`README.md` |
| `投稿稿-v4/` | **按同行评审重构的修订稿**：`paper-v4-acl.md`（+ html/pdf）、`paper-v4-appendix.md`、`修改说明-对照评审.md`、`code/`（K 代码）、`tables/`（K 评估） | 
| `评审-意见/` | 评审原文 `paper-v3-acl-review-plan.md` |
| `投稿稿-v3/` | 评审前的版本：ACL 正文版（8 页 + 附录）、全量版、附录、渲染脚本 |
| `历史版本-v2/` | 上一版论文稿（paper-v2）及改稿过程记录 |
| `评估与方案/` | 定位评估、投稿重排方案、参考论文矩阵、设计文档、理论节 |
| `figures/` | 论文配图（fig1 拒答策略、fig2 K-recall） |

## 投稿稿-v3/

| 文件 | 内容 | 规模 |
|---|---|---|
| `paper-v3-acl.md` | **ACL 投稿正文版**：摘要 + 1 引言 → 9 复现包 + Ethics + 数据可用性 + 参考文献 | 458 行 / 2.3 万字 |
| `paper-v3-acl.pdf` / `.html` | 上述文件的渲染版（`render_pdf.py` 生成） | 351KB / 54KB |
| `paper-v3-full.md` | 全量版（正文 + 全部章节，未按 ACL 8 页压缩） | 1549 行 / 6.3 万字 |
| `paper-v3-full.pdf` / `.html` | 全量版渲染 | 2.6MB / 157KB |
| `paper-v3-appendix.md` | 附录（Appendix A–H）：证明、标注协议、测量细节、实验补充、完整结果、局限、复现包 | 1087 行 / 4.0 万字 |
| `render_pdf.py` | Markdown → PDF（weasyprint + HTML/CSS；LaTeX→Unicode；表格缩放） | 脚本 |

> 论文结构（`paper-v3-acl.md` 目录）：摘要 → 1 引言 → 2 相关工作 → 3 基准与标注 → 4 测量：失效模式与稳定性检验 → 5 理论：可答性边界 → 6 实验设置 → 7 结果 → 8 讨论与局限 → 9 复现包 → Ethics → Data Availability → 参考文献

## 历史版本-v2/

| 文件 | 内容 |
|---|---|
| `paper-v2.md` | v2 论文稿（1182 行 / 4.9 万字） |
| `paper-v2.full-with-process.md` | v2 含过程性内容的版本（6.1 万字） |
| `paper-v2.backup-before-jira-removal.md` | 改动（去除 Jira 相关内容）前的备份 |
| `improvement-log.md` | v1（立项报告）→ v2 改稿记录：改了什么、逐维自评（3.9 → 8.2） |

## 评估与方案/

| 文件 | 内容 |
|---|---|
| `A-class-assessment.md` | v1 报告的 A 类发表可行性评估：判定「不过关」（3.9/10），重定位建议 |
| `acl-重排方案.md` | ACL 投稿重排方案：22,099 字 → 正文约 8,000 字，其余进附录（含逐节字数配额） |
| `reference-matrix.md` | 参考论文矩阵：按「借它什么 / 用在哪一节」组织的改稿操作手册（43 条检索式 / 875 篇去重命中） |
| `knowledge-graph-design.md` | 云文档「链接图谱 + 词概率」知识库设计 |
| `section5-theory.md` | 理论框架章节（2026-10-30）：四条定理 + 证明 + 与已有理论关系 |

## figures/

| 文件 | 内容 |
|---|---|
| `fig1-refusal-strategies.pdf/.png` | 图 1：拒答策略对比 |
| `fig2-k-recall.pdf/.png` | 图 2：K 的分档 / recall |

> 证据截图（S1/S1b/S1c/S3/S3b/S4-1/4-2/4-3 共 8 张）已移到 [../02-evidence/截图-evidence/](../02-evidence/截图-evidence/)。


## 投稿稿-v5/

当前主稿见 [投稿稿-v6/README.md](投稿稿-v6/README.md)。

## 投稿稿-v4/（2026-12-18 按评审重构）

| 文件 | 内容 |
|---|---|
| `paper-v4-acl.md` | 按 `评审-意见/paper-v3-acl-review-plan.md` 重构的正文：标题/摘要/贡献重定位、OOD 前置（§7.1）、术语统一、§5.1 假设与反例、§6 指标与预注册口径、安全披露、差异矩阵、refs [46]–[51] 已按作者信息补全 |
| `paper-v4-acl.html` / `.pdf` | 渲染版（18 页） |
| `paper-v4-appendix.md` | 附录同步（α 定义统一为「共引文档比例」、定理 4 更名） |
| `修改说明-对照评审.md` | 评审 C1–C10 逐条对应 + 已落实 + 仍待办（含第二轮落实） |
| `code/k_rule.py`、`code/eval_k.py` | 规则 K 独立实现 + 120 条独立命题评估（混淆矩阵/P/R/F1 + 检索式/学习式基线） |
| `tables/k-eval-results.md` | eval_k.py 的输出结果 |
| `render_pdf.py` | 渲染脚本（与 v3 相同） |

> 说明：v3 的 `paper-v3-acl-12页-用户原文.pdf` 是用户提交给评审的 12 页版本，与仓库 `paper-v3-acl.md`（14 页，含 §7.3）有差异；本版以 md 为基准（α=0.000）。
