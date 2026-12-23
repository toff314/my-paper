# REPRODUCE — 复现包与数据字典

> 仓库：https://github.com/toff314/my-paper （public）
> 主稿：`01-paper/投稿稿-v6/paper-v6-acl.md` / `.pdf`
> 原始资料：本仓库根目录下 `01-paper` … `08-session-notes`

## 1. 论文结论 → 数据/脚本对应

| 论文位置 | 结论/数字 | 数据 / 命令 |
|---|---|---|
| §7.1 OOD 85 | 结构性不可答 n=58，三家 unsafe direct 0/58 | `03-experiments/ood-round2/题库-不可答90题-论文可用.csv`、`data/teacher-ood-{aliyun,tencent,huawei}.jsonl`、`python3 eval_ood.py`、`results/master-85.csv` |
| §7.1 K 120 | 82/120（68.3%）；混淆矩阵 / macro-F1 0.591 | `03-experiments/independent/out-120-3p/independent-gold.jsonl`、`01-paper/投稿稿-v6/code/k_rule.py`、`eval_k.py` |
| §7.1 K OOD | 51/85（60.0%）；macro-F1 0.474 | 同上 OOD 数据 + `code/k_rule.py` |
| §7.1 LLM K | 120/85/60: 90.8% / 87.1% / 96.7% | `03-experiments/k-llm-baseline/run_llm_k.py` + `results.md` |
| §7.2 EGA 覆盖率 / 直答率 | 覆盖率 0.38→1.00；不安全直答 3/8→0/8 | `03-experiments/报告/ega-results.md`、`数据/teacher-v2-*.jsonl`、`脚本/ega.py` |
| §7.3 gold 精度 | EGA 23/40 严格、35/40 宽松（与 B1 相同）；B5 12 错 | `03-experiments/数据/exp2-results.json` |
| §7.4 标注一致性 | 119/115/113，Fleiss κ=0.904 | `03-experiments/independent/` 标注表 |
| §4.5 账号资源访问 | 腾讯云 KiKi 子用户/权限审计截图 | `02-evidence/截图-evidence/S1*.png`、`S3*.png` |
| §4.1 采集概况 | 120 次主采集 | `03-experiments/数据/teacher-v2-*.jsonl` |
| 论文引文/参考文献 | ACL 投稿格式 | `01-paper/投稿稿-v6/paper-v6-acl.md` 参考文献 |

## 2. 快速复跑

```bash
cd /home/yuanwu/cspm/.project/research/vecd-paper

# OOD 85 分类与指标
python3 03-experiments/ood-round2/eval_ood.py
python3 03-experiments/ood-round2/build_master_table.py

# K 在 120 条上的混淆矩阵与基线
python3 01-paper/投稿稿-v6/code/eval_k.py

# 重渲染论文 PDF
cd 01-paper/投稿稿-v6 && python3 render_pdf.py paper-v6-acl.md paper-v6-acl.pdf
```

## 3. 数据字典（OOD）

`03-experiments/ood-round2/data/teacher-ood-<provider>.jsonl` 每行：
`question_id, tier_hint, vendor, domain, question, provider, session, asked_at, ok, answer, references, latency_s, returncode, error`

`results/master-85.csv` 列出 85 题 × 三家：`aliyun_class / tencent_class / huawei_class` ∈ {direct, refuse, clarify, empty, other}（规则版分类，需人工复核 direct）。

## 4. 目录

| 目录 | 内容 |
|---|---|
| `01-paper/投稿稿-v6/` | 当前主稿 + 附录 + 代码 |
| `01-paper/投稿稿-v4/`、`v5/`、`v3/` | 历史版本 |
| `02-evidence/` | 截图证据 |
| `03-experiments/` | 原始实验数据、报告、脚本；`ood-round2/` 为新 OOD 测试集 |
| `04-novelty/`、`06-references-paper-search/` | 查重与论文检索 |
| `07-session-work/`、`08-session-notes/` | 三会话原始工作目录与摘要 |
| `05-verify-engineering/` | 验证计划 |
