# 04-novelty — 查重与检索式

> 目的：确认 VECD / MultiCloud-CSPM-Bench 的思路是否被做过、撞车到什么程度。
> 来源：`vecd/novelty/`

| 文件 | 内容 |
|---|---|
| `novelty-report.md` | 查重（Novelty Check）报告：结论、撞车程度、改进建议 |
| `queries/` | 10 批检索式（a–h、cite、theory），对应 `/home/yuanwu/papers` 的 `batch_search.py` 批量检索 |

## queries/ 一览

| 文件 | 说明 |
|---|---|
| `queries-a.txt` | 第 1 批检索式 |
| `queries-b.txt` | 第 2 批检索式 |
| `queries-c.txt` | 第 3 批定向复核检索 |
| `queries-cite.txt` | claim level factuality evaluation large language models |
| `queries-d.txt` | 第 4 批定向复核检索 |
| `queries-e.txt` | 方法论范本检索 |
| `queries-f.txt` | 经典评测范式检索（OpenAlex 主） |
| `queries-g.txt` | 知识图谱 × 文档链接 × 概率关联 |
| `queries-h.txt` | 知识图谱 × 文档链接：确认「无内容检索」是否空白 |
| `queries-theory.txt` | selective prediction risk coverage bound |

> 检索结果（75 条 query × 1529 条命中）已合并到 [../06-references-paper-search/papers-index.md](../06-references-paper-search/papers-index.md)。
