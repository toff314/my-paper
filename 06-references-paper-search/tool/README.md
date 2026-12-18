# papers · 论文雷达

"渠"内容体系的采集半区：每日抓取 arXiv / Cryptology ePrint / Hugging Face Daily Papers 的新论文，去重 → L1 关键词过滤 → L2 信号分排序 → 生成日报三件套。展示与开渠消费由相邻的 [zhihu-wiki](https://github.com/)（web-system）负责，两边唯一的交接面是 `output/` 目录。

## 安装

```bash
cd /home/yuanwu/papers
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

依赖只有四个（均固定版本）：`requests`、`pyyaml`、`jinja2`（运行时）+ `pytest`（开发）。
系统 Python 已预装全部依赖时可直接用 `python3 -m src`，不必建 venv。

## 配置

| 文件 | 作用 |
|---|---|
| `config/config.yaml` | 联系邮箱、请求间隔、arXiv 分类、HF 条数、信号分参数与阈值、路径 |
| `config/keywords.yaml` | L1 过滤的四组关键词词表（云与云原生 / AI与大模型 / AI安全 / 网络安全与数据安全） |

**第一步必须做**：把 `config/config.yaml` 的 `contact_email` 改成真实邮箱（合规要求，User-Agent 必须带联系方式）。

词表校准流程：

```bash
# 第一天跑全量（不过滤），观察未命中分布
.venv/bin/python -m src --all
# 按需增删 config/keywords.yaml 里的词，之后每天正常模式
.venv/bin/python -m src
```

## 运行

```bash
.venv/bin/python -m src                          # 正常日报模式（自动取最新可得日期）
.venv/bin/python -m src --date 2026-10-20        # 回填指定日期（限近几日，受各源返回窗口限制）
.venv/bin/python -m src --all                    # 跳过关键词过滤，校准词表用
.venv/bin/python -m src --dry-run                # 只抓取与统计，不写日报
.venv/bin/python -m src --threshold 65           # 临时改重点阈值
.venv/bin/python -m src --offline                # 用 tests/fixtures 样例响应，零网络
```

离线演示（生成一天的示例日报）：

```bash
.venv/bin/python -m src --offline --date 2026-10-21
```

## 检索（论文查重与选题调研）

日报是「每日新论文」，检索是「按关键词找已有工作」。两者不共用流水线：
检索不写日报、不入 SQLite 库，只落 `output/search/`。

```bash
python3 -m src search "version-aware retrieval augmented generation"
python3 -m src search "multi-teacher distillation black-box experts" --source openalex --limit 40
python3 -m src search "claim-level fact verification" --offline --no-write   # 零网络演示

# 批量检索（查重时一次跑几十条）：queries.txt 每行一条，# 开头为注释
python3 scripts/batch_search.py queries.txt --limit 30
```

| 参数 | 说明 |
|---|---|
| `--source` | 检索源，逗号分隔；默认 `arxiv,openalex`（可用 `search.sources` 改默认） |
| `--limit` | 返回条数上限，默认 25 |
| `--offline` | 用 `tests/fixtures/` 样例，不联网 |
| `--no-write` | 只在终端输出，不落盘 |

**为什么需要两个源**：arXiv 覆盖面好但拿不到 ACL／NeurIPS／CCS 正式论文的
venue 与被引数；OpenAlex 是开放学术元数据 API，负责跨 venue 查重。

相关性打分是纯 Python 的 idf 加权词袋余弦（标题＋摘要），不引入 sklearn/numpy。
分数只用于**排序**，不能当“雷同度”结论——查重结论必须逐篇读摘要比对贡献点。

产物：

```
output/search/
├── YYYY-MM-DD-<query-slug>.json   # 全量命中（含摘要、venue、被引、标题命中词）
└── YYYY-MM-DD-<query-slug>.md     # 人读版：总览表 + 逐条摘要
```

## cron

`crontab -e` 加一行（北京时区 07:00，避开 arXiv 发布延迟与整点高峰）：

```cron
0 7 * * * /home/yuanwu/papers/scripts/cron/daily.sh
```

脚本内使用 `.venv` 的 Python，日志追加到 `logs/daily.log`。

**默认报告日期 = 最新可得日期**（不传 `--date` 时）：arXiv 每日 announce 发生在美国东部
20:00（北京 08:00），北京早晨 07:00 运行时「日历今天」往往还没有新论文。此时 pipeline
自动取抓取条目里最大的 `published_at`（≤ 今天）作为报告日期——今天已 announce 则报今天
（与原行为一致），今天还没有则落到昨天等最近有论文的日期，不产出空日报。论文仍归属首次
入库日的日报，幂等语义不变。

## output 目录约定（与 zhihu-wiki 的交接面）

```
output/
├── daily/
│   ├── YYYY-MM-DD.json     # 论文数组，按 signalScore 降序
│   ├── YYYY-MM-DD.md       # 人读日报（顶部「今日水情」节）
│   └── YYYY-MM-DD.html     # 自包含 HTML，无外部依赖
└── papers/
    └── <slug>/             # slug = 源-编号 的 URL 安全形式，如 arxiv-2510.01234
        ├── paper.json      # 元数据全量（signalScore/signals/matchedKeywords/...）
        ├── notes/          # 预留：AI 笔记（P0 不做）
        └── translation/    # 预留：翻译（P0 不做）
```

`YYYY-MM-DD.json` 单篇字段：`source / externalId / title / authors / abstract / url / categories / signalScore / signals / matchedKeywords / publishedAt / slug`。重点论文 = `signalScore ≥ threshold`（默认 70），全部落 `papers/<slug>/paper.json`。

日报幂等语义：一篇论文只归属它**首次入库**那天的日报，重复运行不会重复计数（SQLite 主键 = `sha1(源:externalId)`）。

## 测试

```bash
.venv/bin/python -m pytest
```

全部用 `tests/fixtures/` 样例响应，不发起真实网络请求。

## 合规红线（务必遵守）

1. 只使用官方 API/RSS（arXiv API、ePrint RSS、HF 公开端点）；
2. User-Agent 携带联系邮箱（`papers-radar/1.0.0 (mailto:...)`）；
3. arXiv 请求间隔 ≥ 3 秒（`HttpClient` 强制），ePrint RSS 每日一次；
4. 只存元数据，不下载 PDF；抓取结果仅供个人学习研究，不二次发布；
5. 绝不使用 Sci-Hub 及任何盗版通道。

方案细节见 `~/zhihu-wiki/论文源调研与每日爬取方案报告.md`（§3.2 各源接口、§3.3 去重、§3.4 过滤分层、§3.6 合规红线）。
