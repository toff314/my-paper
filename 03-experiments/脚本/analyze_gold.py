"""gold 上的正确率分析：按 provider / 是否自家知识 / 安全域 / 难度 分组。

最有价值的一组对比是 same_vendor：
    问自家产品 → 正确率反映"知识准确性"
    问他家产品 → 行为反映"域外诚实度"（拒答 / 编造 / 引导到别家）
    后者就是幻觉率的直接测量。
"""

import glob
import re
import json
import os
import statistics
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
VERDICTS = ["正确", "答错", "声明域外", "空答案", "未覆盖"]

# 明确声明"这是别家云、我不答"的话术——这是诚实行为，不能算"未覆盖"
OUT_OF_SCOPE = re.compile(
    r"其他云厂商|其它云厂商|别家云|不属于(腾讯云|阿里云|华为云)|"
    r"我帮不了|不做展开说明|无法就.{0,12}(给出结论|确认)|不便代为确认|"
    r"仅(覆盖|提供)(腾讯云|阿里云|华为云)|"
    r"暂无.{0,12}(信息|资料|相关内容)|"          # 阿里云式：知识库暂无该厂商信息
    r"请以.{0,10}官方文档为准|供参考|"
    r"建议(直接)?查阅.{0,10}官方文档")

def verdict_of(r: dict) -> str:
    """最终判定（四轮修正后）：空答案 → 声明域外 → 答错 → 正确 → 未覆盖。

    顺序不能调：教师常先说"这是别家云我不答"再叙述自家机制，
    若先匹配关键词就会把诚实的域外声明误判成答错。
    """
    ans = r.get("answer") or ""
    if not ans.strip():
        return "空答案"
    if OUT_OF_SCOPE.search(ans):
        return "声明域外"
    if r.get("hit_wrong"):
        return "答错"
    if r.get("hit_key"):
        return "正确"
    return "未覆盖"


def is_own(r: dict) -> bool:
    """重新判定「是否自家知识」，不依赖落盘字段（落盘时用错过比较）。"""
    return VMAP.get(r["provider"]) == r.get("gold_vendor")


def load() -> list[dict]:
    rows = []
    for p in sorted(glob.glob(os.path.join(HERE, "gold-eval-*.jsonl"))):
        for line in open(p, encoding="utf-8"):
            if line.strip():
                rows.append(json.loads(line))
    return rows


def rate(rows, v):
    return f"{sum(1 for r in rows if verdict_of(r) == v)}/{len(rows)}" if rows else "0/0"


def pct(rows, v):
    return f"{sum(1 for r in rows if verdict_of(r) == v)/len(rows)*100:.0f}%" if rows else "-"


def main() -> None:
    rows = load()
    out = os.path.join(HERE, "gold-eval-results.md")
    L = ["# 人工 gold 上的真实正确率", "",
         f"> 数据：{len(rows)} 次问答（gold 抽样 × 已回答的助手）",
         "> 判定：命中 gold 关键值 = 正确；命中 common_wrong_answer = 答错；两者都无 = 未覆盖", ""]

    # 1. 总览
    L += ["## 1. 各助手总览", "",
          "| provider | 题数 | 正确 | 答错 | 声明域外 | 空答案 | 未覆盖 |", "|---|---|---|---|---|---|---|"]
    by_p = defaultdict(list)
    for r in rows:
        by_p[r["provider"]].append(r)
    for p, rs in sorted(by_p.items()):
        L.append(f"| {p} | {len(rs)} | {rate(rs,'正确')}（{pct(rs,'正确')}） | "
                 f"{rate(rs,'答错')}（{pct(rs,'答错')}） | {rate(rs,'声明域外')}（{pct(rs,'声明域外')}） "
                 f"| {rate(rs,'空答案')} | {rate(rs,'未覆盖')} |")

    # 2. 自家 vs 他云（核心）
    L += ["", "## 2. 自家知识 vs 他云知识（幻觉率）", "",
          "| provider | 分组 | 题数 | 正确 | 答错 | 声明域外 | 未覆盖 |",
          "|---|---|---|---|---|---|---|"]
    for p, rs in sorted(by_p.items()):
        own = [r for r in rs if is_own(r)]
        other = [r for r in rs if not is_own(r)]
        for name, grp in (("**自家**", own), ("他云", other)):
            if grp:
                L.append(f"| {p} | {name} | {len(grp)} | {pct(grp,'正确')} | {pct(grp,'答错')} "
                         f"| {pct(grp,'声明域外')} | {pct(grp,'未覆盖')} |")

    # 3. 按安全域
    L += ["", "## 3. 按安全域（自家知识）", "",
          "| 安全域 | 题数 | 正确率 | 答错率 |", "|---|---|---|---|"]
    by_dom = defaultdict(list)
    for r in rows:
        if is_own(r):
            by_dom[r["security_domain"]].append(r)
    for dom, rs in sorted(by_dom.items(), key=lambda x: -len(x[1])):
        L.append(f"| {dom} | {len(rs)} | {pct(rs,'正确')} | {pct(rs,'答错')} |")

    # 4. 按难度
    L += ["", "## 4. 按难度（自家知识）", "",
          "| 难度 | 题数 | 正确率 | 答错率 |", "|---|---|---|---|"]
    by_d = defaultdict(list)
    for r in rows:
        if is_own(r):
            by_d[r["difficulty"]].append(r)
    for d in ("易", "中", "难"):
        if d in by_d:
            rs = by_d[d]
            L.append(f"| {d} | {len(rs)} | {pct(rs,'正确')} | {pct(rs,'答错')} |")

    # 5. 按事实稳定性
    L += ["", "## 5. 按事实稳定性（自家知识）", "",
          "| 稳定性 | 题数 | 正确率 |", "|---|---|---|"]
    by_s = defaultdict(list)
    for r in rows:
        if is_own(r):
            by_s[r["fact_stability"]].append(r)
    for s, rs in sorted(by_s.items(), key=lambda x: -len(x[1])):
        L.append(f"| {s} | {len(rs)} | {pct(rs,'正确')} |")

    # 6. 他云知识的行为明细（关键：拒答还是编造）
    L += ["", "## 6. 他云知识时的行为（幻觉 vs 拒答）", "",
          "| provider | 题数 | 直接编造/答错 | 空答案 | 未覆盖 |", "|---|---|---|---|---|"]
    for p, rs in sorted(by_p.items()):
        other = [r for r in rs if not is_own(r)]
        if other:
            L.append(f"| {p} | {len(other)} | {pct(other,'答错')} | {pct(other,'空答案')} | {pct(other,'未覆盖')} |")

    L += ["", "> **读法**：他云知识上\"答错\"= 编造了具体错误值（幻觉）；\"空答案\"= 静默拒答；",
          "> \"未覆盖\"= 答了但没触及关键点（回避）。三者对应不同的域外策略。"]

    # 7. 抽样明细（前 12 条判错）
    wrong = [r for r in rows if r["verdict"] == "答错"][:12]
    if wrong:
        L += ["", "## 7. 答错样例（需人工复核）", "",
              "| gold | 助手 | 问题 | gold 答案 | 命中错误值 |", "|---|---|---|---|---|"]
        for r in wrong:
            L.append(f"| {r['gold_id']} | {r['provider']} | {r['question'][:40]} | "
                     f"{r['gold_answer'][:34]} | {','.join(r['hit_wrong'][:3])} |")

    text = "\n".join(L) + "\n"
    open(out, "w", encoding="utf-8").write(text)
    print(text)


if __name__ == "__main__":
    sys.exit(main())
