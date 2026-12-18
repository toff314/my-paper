# AGENTS.md · papers 论文雷达

## 项目结构

```
papers/
├── config/
│   ├── config.yaml          # 全局配置（邮箱、间隔、信号分、路径）
│   └── keywords.yaml        # L1 关键词四组词表
├── src/
│   ├── main.py              # CLI 入口与流水线编排（python -m src）
│   ├── config.py            # 配置加载（唯一权威来源 config/）
│   ├── http.py              # HttpClient（UA 带邮箱 + 间隔 >=3s）/ FixtureHttpClient
│   ├── models.py            # Paper 数据类（uid = sha1(源:externalId)，slug 属性）
│   ├── store.py             # SQLite 去重（cache/papers.db，重复运行不重复计数）
│   ├── filters.py           # L1 关键词过滤（--all 为 passthrough 校准模式）
│   ├── signals.py           # L2 信号分：sourceWeight × (50 + code 20 + 热度 30)
│   ├── summarize.py         # 「今日水情」规则式总结（不调用 AI）
│   ├── report.py            # 日报三件套 + papers/<slug>/paper.json
│   ├── search.py            # 检索（查重/选题）：编排 + idf 词袋余弦 + json/md 落盘
│   ├── adapters/            # arxiv.py / eprint.py / hf_daily.py
│   │                        # arxiv_search.py（关键词检索）/ openalex.py（跨 venue）
│   └── templates/           # jinja2：daily.md.j2 / daily.html.j2（青墨 #1a6b5a）
├── scripts/cron/daily.sh    # cron 入口（07:00，日志 logs/daily.log）
├── tests/                   # pytest，fixtures 驱动，零真实网络
└── output/                  # 与 zhihu-wiki 的唯一交接面
    ├── daily/               # YYYY-MM-DD.{json,md,html}
    ├── papers/<slug>/       # 重点论文（paper.json + notes/ translation/ 预留）
    └── search/              # 检索结果（YYYY-MM-DD-<query>.json/.md），不入库、不写日报
```

## 关键决策（改代码前必读）

- **日报归属日 = 首次入库日**（first_seen），不是 publishedAt；重复运行同一天幂等。
- **信号分公式**：`score = sourceWeight × (base 50 + code_bonus 20 + upvotes 热度 30)`。eprint 有代码正好 70 = 默认阈值；arXiv 上限 80；HF 上限 60（精选榜天然当不了"重点"，符合来源权威度排序）。改参数只动 `config/config.yaml`。
- **externalId 去版本号**（`2510.01234v2` → `2510.01234`），同一论文挂多分类/多源靠 uid 去重。
- **回填限制**：`--date` 只能取近几日（各源按最新排序返回，窗口外取不到）。
- **检索与日报分离**：`search` 子命令不写日报、不入 SQLite，只落 `output/search/`；
  arXiv 先短语检索、无命中才降级分词 AND（长 query 短语检索常为 0 结果）；
  OpenAlex 只在检索路径使用，不进日报信号分体系。
- **CLI 向后兼容**：无子命令时仍是日报流水线，`search` 由 `main()` 手动分流，
  不用 argparse subparsers（避免破坏既有 `--date/--all/--dry-run` 调用）。

## 守则

- 合规红线：UA 带邮箱、arXiv 间隔 ≥3s、ePrint RSS 每日一次、只存元数据不下载 PDF（重点论文例外：阈值以上论文下载 paper.pdf 到本地供翻译流水线消费，Caddy 屏蔽 *.pdf 不对外公开）。
- 检索同样受合规红线约束：只用 arXiv 官方 API 与 OpenAlex 开放 API，不碰 Sci-Hub；
  `config.yaml` 的 `contact_email` 必须是真实邮箱（OpenAlex polite pool 与 arXiv UA 都靠它）。
- 注释少而精，docstring 用中文。
- 改动后跑 `.venv/bin/python -m pytest`（必须全绿）与 `python -m src --help`。
- 关键词词表修改后建议跑 `--all` 对比校准。
- `cache/`、`logs/`、`.venv/` 不入库；`output/` 日报与 paper.json 入库（与 weread 惯例一致）。
