# 06-references-paper-search — 论文检索（papers 工具输出）

> 来源：`/home/yuanwu/papers/`（独立的论文雷达/检索工具）
> 用途：VECD 查重的检索结果（2026-10-28 / 10-30 / 11-03 三批）。

## 目录

| 路径 | 内容 |
|---|---|
| `papers-index.md` | **合并索引**：75 个检索式的 1529 条命中，按标题去重后 1407 篇；含检索式清单、Top 30 高引用、全量按时间倒序表 |
| `papers-index.csv` | 同上，机器可读版（title / year / venue / source / citations / url / queries） |
| `search/` | 原始检索结果：75 个 query ×（json + md），文件名 `日期-slug` |
| `daily/` | 论文日报（2026-10-21 / 10-27 等）：md/json/html |
| `papers/` | `output/papers` 的论文快照（目前只有 `eprint-2026-1234/` 一份）；`daily/*.md` 里指向 `../papers/arxiv-*` 的链接在原仓库也缺文件（原始上线时就只落了这一份） |
| `tool/` | papers 工具的 README、AGENTS、config、scripts（复现检索用） |

## 检索结果日期分布（search/）

| 日期 | 文件数 |
|---|---|
| 2026-10-28 | 92 |
| 2026-10-30 | 24 |
| 2026-11-03 | 34 |

## 复现方式（来自 /home/yuanwu/papers/README）

```bash
cd /home/yuanwu/papers
python3 scripts/batch_search.py <检索式文件> --limit 30
```

> 说明：`search/*.json` 结构 = `{query, sources, searchedAt, total, hits[]}`；hits 字段含
> `title / authors / abstract / venue / publishedAt / url / pdfUrl / citations / source / externalId / score`。
