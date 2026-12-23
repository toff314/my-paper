# VECD 论文资料包（统一整理版）

> 论文：**面向多云安全问题的商业云助手失效模式：测量、基准与证据门控**
> MultiCloud-CSPM-Bench: Measuring and Mitigating Failure Modes of Commercial Cloud Assistants on Multi-Cloud Security Questions
> 目标：ACL 长文（单篇，正文 8 页 + 附录）
> 整理日期：2026-12-18
> 来源：`/home/yuanwu/cspm/.project/research/vecd/` + `/home/yuanwu/papers/` + `.agents/runs/{91caf45a,0e98d21f,d4338914}` + 会话记录
> GitHub 仓库：https://github.com/toff314/my-paper（全部资料已上传，`main` 分支）
> 说明：本目录是**阅读整理副本**（分类重排 + 内容索引），**原目录未改动**；本次新增的只有各目录的 `README.md` 与整理文档。

## 目录地图

| 目录 | 文件数 | 内容 | 先看 |
|---|---|---|---|
| `01-paper/` | 36 | **论文稿与评估**：v3 投稿稿（ACL 正文/全量/附录 + pdf/html）、v2 历史稿、改稿记录、评估与重排方案、figures | [01-paper/README.md](01-paper/README.md) |
| `02-evidence/` | 13 | **证据与截图**：证据清单、截图操作指南、要截图的问题、8 张命名截图 | [02-evidence/README.md](02-evidence/README.md) |
| `03-experiments/` | 178 | **实验**：13 份报告、35 份数据、26 个脚本、7 个子目录（alpha-scan / annotation-batch / independent / manual-collection / ega-independent / docs / verify） | [03-experiments/00-实验总览.md](03-experiments/00-实验总览.md) |
| `04-novelty/` | 12 | **查重**：novelty-report + 10 批检索式 | [04-novelty/README.md](04-novelty/README.md) |
| `05-verify-engineering/` | 5 | **验证计划与工程**：4 周数据重建时间表、配额方案、可答性路由 | [05-verify-engineering/README.md](05-verify-engineering/README.md) |
| `06-references-paper-search/` | 298 | **论文检索**：75 个检索式原始结果 + 合并索引（1529 命中→1407 篇）+ 日报 + 工具配置 | [06-references-paper-search/papers-index.md](06-references-paper-search/papers-index.md) |
| `07-session-work/` | 484 | **三会话的工程工作目录**：91caf45a 论文评估 / 0e98d21f 标注 / d4338914 独立命题 | [07-session-work/README.md](07-session-work/README.md) |
| `08-session-notes/` | 5 | **会话记录整理**：三个论文会话的摘要 + cloud-ai-cli 记录 | [08-session-notes/00-索引.md](08-session-notes/00-索引.md) |
| `vecd-README-原始.md` | 1 | `vecd/` 原始 README（原目录说明，保持不变） | — |

## 阅读路线

1. **论文正文（当前）** → [01-paper/投稿稿-v6/paper-v6-acl.md](01-paper/投稿稿-v6/paper-v6-acl.md)；历史版见 [投稿稿-v3](01-paper/投稿稿-v3/paper-v3-acl.md)
   - 要细节 → [paper-v3-full.md](01-paper/投稿稿-v3/paper-v3-full.md) + [paper-v3-appendix.md](01-paper/投稿稿-v3/paper-v3-appendix.md)
   - 要对照旧版 → [01-paper/历史版本-v2/paper-v2.md](01-paper/历史版本-v2/paper-v2.md)
2. **看数据与结论** → [03-experiments/00-实验总览.md](03-experiments/00-实验总览.md)
   - 教师行为 pilot → [03-experiments/报告/REPORT.md](03-experiments/报告/REPORT.md)
   - EGA 对比 → [03-experiments/报告/ega-results.md](03-experiments/报告/ega-results.md)
   - gold 评测 → [03-experiments/报告/gold-eval-results.md](03-experiments/报告/gold-eval-results.md)
3. **看证据** → [02-evidence/](02-evidence/)（截图）+ [01-paper/figures/](01-paper/figures/)
4. **看查重/文献** → [04-novelty/novelty-report.md](04-novelty/novelty-report.md) → [06-references-paper-search/papers-index.md](06-references-paper-search/papers-index.md)
5. **看过程** → [05-verify-engineering/](05-verify-engineering/)（验证计划）→ [08-session-notes/](08-session-notes/)（会话摘要）→ [07-session-work/](07-session-work/)（工作目录）

## 整理做了什么

1. **分类**：原 `vecd/assessment/` 拆成 `01-paper/`（4 个子类）+ `02-evidence/`；`vecd/experiments/` 根目录散布的 md/py/jsonl 归入 `报告/ 数据/ 脚本/`，7 个子目录原名保留；`04-novelty/queries-*.txt` 归入 `queries/`；`06` 拆 search/daily/tool。
2. **每个文件有说明**：各目录 `README.md` 逐文件列出「文件 → 内容摘要」（`03-experiments/README.md` 覆盖 报告/数据/脚本 全量 74 个文件）。
3. **合并索引**：
   - `06-references-paper-search/papers-index.md` + `.csv`：把 75 个 search JSON 的 1529 条命中合并去重成 1407 篇（标题/年份/venue/来源/引用/链接/检索词）
   - `03-experiments/00-实验总览.md`：把 13 份报告的核心数字汇总一页
   - `08-session-notes/`：把三个论文会话的用户指令、关键决定与产出整理成 4 篇摘要
4. **未改动原目录**：`/home/yuanwu/cspm/.project/research/vecd/`、`/home/yuanwu/papers/`、`.agents/runs/` 原样保留。
5. **未纳入**（与本论文无关）：`.project/nlp-hw/`（11/4 的 NLP 大作业）、星链五预算 PPT（`d42b968a`）、TSC 演讲稿等。

## 来源对照

| 本目录 | 原始位置 |
|---|---|
| `01-paper/`（除 README） | `.project/research/vecd/assessment/` 的论文稿、评估、方案、figures |
| `02-evidence/` | 同上 3 个 md + `assessment/figures/evidence/` |
| `03-experiments/` | `.project/research/vecd/experiments/` |
| `04-novelty/` | `.project/research/vecd/novelty/` |
| `05-verify-engineering/` | `.project/research/vecd/verify/` + `.project/research/vecd/engineering/` |
| `06-references-paper-search/` | `/home/yuanwu/papers/`（output/search、output/daily、README/AGENTS/config/scripts） |
| `07-session-work/` | `.agents/runs/{91caf45a,0e98d21f,d4338914}/(work\|outputs)` |
| `08-session-notes/` | `/root/.qax-fabric/runtime-host/conversations/{91caf45a,0e98d21f,d4338914}`（本次新写的摘要） |
| `vecd-README-原始.md` | `.project/research/vecd/README.md` |

## 会话 ID

- `91caf45a-ce1a-4149-a682-58edf776c640` — 论文搜索与A类发表评估（10/28–11/04）
- `0e98d21f-f979-47f5-8570-44461fb0e8db` — 完成100个标注任务（10/29–11/02）
- `d4338914-e72f-491c-9371-6ec58bf1af37` — 题目需求CSV任务执行（11/03）
