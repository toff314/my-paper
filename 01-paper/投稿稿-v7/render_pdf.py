#!/usr/bin/env python3
"""把 paper-v3-acl.md 渲染成 PDF（weasyprint + HTML/CSS）。

处理要点：
- 中文用系统字体（文泉驿微米黑 / Droid Sans Fallback）
- LaTeX 行内公式转 Unicode 近似（weasyprint 不支持 KaTeX/MathJax）
- 43 个表格统一小字号 + 自动换行，避免溢出页面
- 图片按比例缩放

用法：
    python3 render_pdf.py [input.md] [output.pdf]
"""

import os
import re
import sys

import markdown
from weasyprint import HTML

HERE = os.path.dirname(os.path.abspath(__file__))

# ---- LaTeX → Unicode（覆盖本文用到的全部符号）----
GREEK = {
    r"\alpha": "α", r"\beta": "β", r"\gamma": "γ", r"\delta": "δ",
    r"\varepsilon": "ε", r"\epsilon": "ε", r"\Delta": "Δ",
    r"\sigma": "σ", r"\rho": "ρ", r"\kappa": "κ", r"\theta": "θ",
    r"\lambda": "λ", r"\mu": "μ", r"\pi": "π", r"\tau": "τ",
}
SYMBOLS = {
    r"\to": "→", r"\rightarrow": "→", r"\le": "≤", r"\ge": "≥",
    r"\iff": "⟺", r"\neq": "≠", r"\times": "×", r"\cdot": "·",
    r"\in": "∈", r"\sum": "∑", r"\infty": "∞", r"\square": "□", r"\ne": "≠", r"\mid": "|", r"\quad": "  ",
    r"\tfrac12": "½", r"\frac12": "½",
}


def latex_to_unicode(expr: str) -> str:
    """把一段行内公式转成可读的 Unicode 近似。"""
    s = expr
    for k, v in GREEK.items():
        s = s.replace(k, v)
    for k, v in SYMBOLS.items():
        s = s.replace(k, v)
    # 简单分式 \frac{A}{B} → A/B
    s = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2", s)
    s = re.sub(r"\\tfrac\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2", s)
    # 去掉剩余的反斜杠命令与花括号
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = s.replace("{", "").replace("}", "")
    s = s.replace("$", "")
    return s.strip()


def convert_math(md: str) -> str:
    """$$ 块级公式 与 $ 行内公式 分别处理。"""
    md = re.sub(r"\$\$(.+?)\$\$", lambda m: "**" + latex_to_unicode(m.group(1)) + "**", md, flags=re.S)
    md = re.sub(r"(?<!\$)\$(?!\$)(.+?)(?<!\$)\$(?!\$)", lambda m: latex_to_unicode(m.group(1)), md)
    return md


CSS = """
@page {
  size: A4;
  margin: 20mm 18mm 18mm 18mm;
  @bottom-center { content: counter(page) " / " counter(pages); font-size: 8pt; color: #888; }
}
@page :first { margin-top: 16mm; }

body {
  font-family: "WenQuanYi Micro Hei", "Droid Sans Fallback", sans-serif;
  font-size: 10pt;
  line-height: 1.65;
  color: #1a1a1a;
  text-align: justify;
}

h1 {
  font-size: 17pt; text-align: center; margin: 0 0 4mm 0; line-height: 1.35;
}
h2 { font-size: 12.5pt; margin: 7mm 0 2.5mm 0; padding-bottom: 1mm; border-bottom: 0.6pt solid #ccc; page-break-after: avoid; }
h3 { font-size: 11pt; margin: 5mm 0 2mm 0; page-break-after: avoid; }
h4 { font-size: 10pt; margin: 4mm 0 1.5mm 0; page-break-after: avoid; }

p { margin: 0 0 2.2mm 0; }

/* 表格：小字号 + 自动换行，防止溢出 */
table {
  width: 100%; border-collapse: collapse; margin: 2.5mm 0 3.5mm 0;
  font-size: 8pt; line-height: 1.4;
  page-break-inside: avoid;
}
thead { background: #f2f2f2; }
th, td {
  border: 0.4pt solid #bbb; padding: 1.2mm 1.6mm;
  vertical-align: top; word-break: break-word; text-align: left;
}
th { font-weight: bold; }

blockquote {
  margin: 2.5mm 0; padding: 2mm 3mm; border-left: 2pt solid #999;
  background: #fafafa; font-size: 9.3pt; color: #333;
}

code {
  font-family: "WenQuanYi Zen Hei Mono", monospace; font-size: 8.8pt;
  background: #f4f4f4; padding: 0 0.6mm; border-radius: 1px;
}
pre { background: #f6f6f6; padding: 2mm; font-size: 8.5pt; overflow-wrap: break-word; }

img { max-width: 100%; display: block; margin: 3mm auto; }

hr { border: none; border-top: 0.4pt solid #ddd; margin: 4mm 0; }

/* 参考文献列表不换行缩进 */
ol, ul { margin: 1.5mm 0 2.5mm 5mm; padding: 0; }
li { margin-bottom: 1mm; }
"""


def main() -> int:
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "paper-v3-acl.md")
    dst = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "paper-v3-acl.pdf")

    md_text = open(src, encoding="utf-8").read()
    md_text = convert_math(md_text)

    html_body = markdown.markdown(
        md_text,
        extensions=["tables", "fenced_code", "sane_lists", "attr_list"],
    )
    html = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<style>{CSS}</style></head><body>{html_body}</body></html>"""

    html_path = dst.replace(".pdf", ".html")
    open(html_path, "w", encoding="utf-8").write(html)

    HTML(string=html, base_url=HERE).write_pdf(dst)
    size = os.path.getsize(dst) / 1024
    print(f"✓ {dst}  ({size:.0f} KB)")
    print(f"  中间 HTML: {html_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
