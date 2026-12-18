# 投稿稿-v4（按同行评审重构，2026-12-18）

| 文件 | 说明 |
|---|---|
| `paper-v4-acl.md` | 修订后的 ACL 正文（以 `paper-v3-acl.md` 14 页版为基准） |
| `paper-v4-acl.pdf` / `.html` | 渲染版（17 页） |
| `paper-v4-appendix.md` | 附录同步稿：α 定义统一为「被 ≥2 位教师共同引用比例」（与正文一致）、定理 4 更名、旧「此前未报告」措辞修正 |
| `修改说明-对照评审.md` | 评审 C1–C10 的逐条对应 + 已落实 + 仍待办 |
| `code/k_rule.py` | 规则版可答性判定器 K（独立可复现文件） |
| `code/eval_k.py` | 在独立命题 120 条上评估 K 与检索式/学习式基线，输出混淆矩阵 / P/R/F1 |
| `tables/k-eval-results.md` | eval_k.py 的输出（K + 两个基线 + 安全代价加权风险） |
| `render_pdf.py` | 渲染脚本 |

另见：`../评审-意见/paper-v3-acl-review-plan.md`（评审原文）；`../投稿稿-v3/paper-v3-acl-12页-用户原文.pdf`（用户提交的 12 页原文，与 md 有差异，见修改说明）。
