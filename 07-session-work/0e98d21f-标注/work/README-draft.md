# MultiCloud-CSPM-Bench 云知识 Gold Set（100 条）

交付物：

| 文件 | 说明 |
|---|---|
| `cloud-knowledge-gold-set.csv` | 100 条，UTF-8 with BOM，20 列（规范 §8 表头），可直接 Excel 打开 |
| `lint-report.txt` | 机械 lint 全量输出（规范 §7.3 + quote 逐字子串校验） |
| `selection-changes.md` | 相对初始选题目录的改写/替换清单（含原因） |

## 生成方法

1. **选题**：4 云 × 5 安全域 × 5 条 = 100 条，优先「默认值 / 默认权限 / 归属关系 / 默认开关状态 / 匹配顺序」这类反直觉事实。
2. **定位官方文档**：用 `cloud-ai-cli`（阿里云 AI 助理 / 腾讯云 KiKi / 华为云盘古 Doer）取官方文档 URL 候选，再逐条抓页面确认。
3. **抓取正文**：`fetch_page.py` / `fetch_many.py`。阿里云、腾讯云、AWS 直接 HTTP；华为云 `support.huaweicloud.com` 有 EdgeOne WAF 挑战，自动回退 playwright 渲染。
4. **摘原文**：`evidence_quote` 从抓到的正文里逐字摘 1–2 句。
5. **校验**：`lint.py` 全量跑规范 §7.3 清单，另加一条硬规则——**`evidence_quote` 去掉空白后必须是该 `evidence_url` 抓取正文的子串**，防止编造或改写原文。

## 字段状态说明（未虚报）

- `annotator` = `fabric`；`reviewer` = `无`；`review_status` = `linted`
- `pilot_error_rate` = `无（待试点）`
- `difficulty` 为标注时按「懂云但不懂该厂商的人答错概率」的经验预判，**未执行规范 §7.2 的 2 模型 + 3 人盲答试点**；规范要求的 20% 人审抽查也未做（见 `lint-report.txt` 末尾的自动抽检结果，仅作辅助）。

## 复现

```bash
cd <work>
python3 lint.py annotated pages_all          # 全量 lint
python3 to_csv.py annotated ../outputs/cloud-knowledge-gold-set.csv
```

抓取与标注的中间产物（`pages_*/`、`results/`、`annotated/`、`notes-*.md`）保留在同一 run 的 `work/` 下，便于复核任意一条 quote。
