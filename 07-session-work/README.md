# 07-session-work — 三个论文会话的工程工作目录

> 来源：`/home/yuanwu/cspm/.agents/runs/` 下三个会话的 `work/` 与 `outputs/`。
> 这些是会话里实际跑出来的中间产物（页面快照、脚本、AI 回答缓存等），按原样保留。
> 会话本身的文字记录摘要见 [../08-session-notes/](../08-session-notes/)。

## 91caf45a-论文评估（112K / 5 文件）

对应会话 `91caf45a-ce1a-4149-a682-58edf776c640`（10/28–11/04，intent：论文搜索与A类发表评估）

| 文件 | 内容 |
|---|---|
| `candidates.md` / `candidates2.md` / `candidates3.md` | 论文查重候选池（概念覆盖 ≥4 的候选论文，3 轮检索，含摘要） |
| `build_candidates.py` | 生成候选池的脚本 |
| `report.txt` | 某次候选/检索的输出记录 |

## 0e98d21f-标注（8.1M / 358 文件）

对应会话 `0e98d21f-f979-47f5-8570-44461fb0e8db`（10/29–11/02，intent：完成100个标注任务）

| 路径 | 内容 |
|---|---|
| `outputs/cloud-knowledge-gold-set.csv` | **主交付**：云知识 Gold Set 100 条（20 列；4 厂商 × 5 域 × 5 题） |
| `outputs/README.md` | Gold Set 交付说明（分布、字段、配套材料索引） |
| `outputs/lint-report.txt` | 机械 lint 全量输出 + 20% 抽检结果 |
| `outputs/selection-changes.md` | 选题目录 → 最终 100 条的改写/替换清单 |
| `outputs/b60-consistency-check.md` | 第二批 B（60 条）一致性检查 |
| `work/annotate-spec.md` | 云知识标注规范 |
| `work/README-draft.md` | 工作说明草稿 |
| `work/notes-*.md` | 阿里云/腾讯云/华为云/AWS 四份调研笔记 |
| `work/questions.jsonl` | 题目（工作用） |
| `work/annotated/` | 标注好的源数据（aliyun/aws/huawei/tencent 各一份 jsonl） |
| `work/results/` | 云厂商 AI 助手的定位线索（aliyun/huawei/tencent jsonl） |
| `work/pages_*/` | 每条题对应的官方文档正文快照（`pages_aliyun/` 等，首行即 evidence_url） |
| `work/*.py` | 采集/生成/校验脚本（~25 个） |

## d4338914-独立命题（18M / 120 文件）

对应会话 `d4338914-e72f-491c-9371-6ec58bf1af37`（11/03，intent：题目需求CSV任务执行）

| 路径 | 内容 |
|---|---|
| `work/ai-answers/` | 云厂商 AI 助手对 120 条独立命题的回答缓存（I-xxx.json） |
| `work/ai-review.txt`、`ai-compact.txt`、`al-review.txt` | 标注结果/AI 复核记录 |
| `work/out-check/` | 复核输出 CSV / jsonl（A/B 标注、gold） |
| `work/pairs.json`、`rows.py`、`gold-index.txt`、`gold-quotes*.txt` | 题目-答案配对、gold 索引与引文 |
| `work/*.py` | 出题、URL 核验、标注、云助手批量提问（`ask_aliyun_batch.py`、`aliyun_ask.py` 等） |
| `work/*.log`、`urls-report.txt`、`corpus-urls.txt` | 运行日志与 URL 清单 |

> 该会话里明确使用了 `tools/cloud-ai-cli`（第 3 位标注员 chenmo 的标注），详见 08-session-notes。
