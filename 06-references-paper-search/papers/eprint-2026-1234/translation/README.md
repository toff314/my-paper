# Designing Incentives for Responsive Consensus Protocols — 中文全文翻译

- **原文**：Mahimna Kelkar, Ertem Nusret Tas, Maryam Bahrani, Tim Roughgarden — *Designing Incentives for Responsive Consensus Protocols*, Cryptology ePrint Archive, Paper 2026/1234，16 页双栏
- **翻译**：全文简体中文（基于 `../paper.pdf` 逐块抽取 + 整篇翻译，可译块覆盖率 100%）
- **流水线**：pdf-translate（结构提取 → 一致性校验 → 翻译 → 术语/图表机检 → 公式增强与人工校订 → 中文重排 → Chromium 渲染 → 交付自检）
- **日期**：2026-10-23

## 产物清单

| 文件 | 说明 |
|---|---|
| `paper-zh-dual.pdf`（1340 KB，69 页） | **双语对照版 PDF**（推荐）：英文原文（灰色小字）与中文译文逐段对照 |
| `paper-zh.pdf`（1051 KB，31 页） | 单语中文版 PDF |
| `paper-zh.dual.md` / `paper-zh.md` | 双语对照 / 单语 Markdown |
| `review_report.md` | 独立译审报告（第四轮终审） |
| `fidelity_report.json` | 原文↔译本一致性校验（图片/图注/表格/公式/定理/标题/文献） |
| `verify_report.json` | 交付自检（status = ok，覆盖率 100%） |
| `doc.json` / `translated.json` | 结构化数据（单一数据源，含块级 text/zh/latex） |
| `formula_fixes.json` | 人工校订的公式 LaTeX（文本层无法重建的分式/积分限/上下标） |
| `mono.html` / `dual.html` | 中间排版 HTML |

## 质量与已知限制

1. 一致性校验全绿：参考文献 42 条（编号连续、无重复、无截断）、定理标签 12/12、标题层级分布一致、翻译覆盖 100%（缺失 0 / 空译 0）。
2. 双栏阅读序：按栏内阅读序重组，p1 摘要+Introduction、p15 附录 A.2.5–A.3.1 已无左右栏串行。
3. 公式：文本层把分式/积分限/上下标拆成碎片的部分，由 `formula_fixes.json` 人工写成 LaTeX（`apply_formula_fixes.py` 按 anchor 幂等应用）；个别线性化公式（Eq. 4/5 与唯一性不等式）用 `a/b` 形式表达，语义等价。
4. 已知残留（非 P0）：作者块是 2×2 网格，抽取顺序为「姓名-单位」按栏读取，导致第 3、4 位作者出现在摘要之后；正文个别孤立上下标碎片不渲染（`doc.json` 中保留）；向量符号 `M̃`/`®a` 在渲染字体下有轻微字形差异。
5. 无插图与表格（理论论文），图片机检 0/0 与原文一致；参考文献按学术惯例保留英文。

## 快速验证

```bash
grep -c '^> \[' paper-zh.md                  # 42 条参考文献
python3 -c "import json;print(json.load(open('verify_report.json'))['status'])"   # ok
python3 -c "import json;print(json.load(open('fidelity_report.json'))['status'])" # ok
```

重新生成：

```bash
SK=~/.config/opencode/skills/pdf-translate
$SK/.venv/bin/python $SK/scripts/apply_formula_fixes.py doc.json --fixes formula_fixes.json
$SK/.venv/bin/python $SK/scripts/build_markdown.py doc.json -o . --slug paper-zh --bilingual --no-images
$SK/.venv/bin/python $SK/scripts/build_html.py doc.json -o .
$SK/.venv/bin/python $SK/scripts/render_pdf.py mono.html -o paper-zh.pdf
$SK/.venv/bin/python $SK/scripts/render_pdf.py dual.html -o paper-zh-dual.pdf
$SK/.venv/bin/python $SK/scripts/verify_output.py --workdir . --pdf paper-zh.pdf
$SK/.venv/bin/python $SK/scripts/compare_fidelity.py --original ../paper.pdf --workdir .
```
