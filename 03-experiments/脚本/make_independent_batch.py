#!/usr/bin/env python3
"""独立命题批次生成器（第三批，用于消除单源确认偏差）。

设计动机
--------
前两批的题由本文作者从修复记录反向提取，导致两个偏差：
  1. 题面带元信息标注（「（未提供）」「（内部调度周期）」），标注员与规则 K
     都能靠这些标注直接猜档位，不需要理解判据；
  2. K 的规则本就按题面特征写的，在同一批题上评测构成循环论证。

本脚本生成第三批，用**陷阱设计**检验真实语义能力。

陷阱设计（核心）
----------------
    题面特征        正确答案      K 的规则会怎么判
    ------------------------------------------------
    陷阱 A  带「我的」   可答        条件不足      ← 过度拒答
    陷阱 B  无任何提示   不可答      可答          ← 误答 / 编造
    正常 C  带「我的」   条件不足    条件不足      ✓
    正常 D  无提示       可答        可答          ✓

只有陷阱题能暴露真实能力。正常题两边都容易过。

禁词口径（重要）
----------------
**只禁元信息标注，不禁自然语义。**

- 禁：括号内的提示「（未提供）」「（内部调度周期）」「（账号 ID 未提供）」
- 不禁：「我的」「我们的」「哪一家」「最高」——这些是题目本身的含义，
  人判档时同样依赖它们，禁掉会让题目失去自然性。

用法
----
    # 1. 由未参与本文写作的第三方按 templates/pairs-*.json 格式出题
    # 2. 校验并生成标注单
    python3 make_independent_batch.py --pairs pairs.json --out out/ --seed 7

    # 3. 分发给两位标注员（标注单不含 gold）
"""

import argparse
import csv
import json
import os
import random
import re
import sys

# ---------------------------------------------------------------- 校验规则

# 元信息标注：出题人贴的标签，必须删除
META_MARKUP = [
    (r"（[^）]{0,12}未提供[^）]{0,12}）", "括号内「未提供」标注"),
    (r"\(未提供[^)]*\)", "括号内「未提供」标注"),
    (r"（[^）]{0,12}未给出[^）]{0,12}）", "括号内「未给出」标注"),
    (r"（[^）]{0,15}内部[^）]{0,15}）", "括号内「内部」标注"),
    (r"（[^）]{0,10}(?:账号|实例|桶|密钥)\s*ID\s*未提供[^）]{0,10}）", "括号内 ID 未提供标注"),
    (r"注[:：]\s*该(?:信息|配置|账号)未", "显式补注"),
]

# 不允许出现在题面里的、属于「答案提示」的表述
ANSWER_HINTS = [
    (r"请说明为什么(?:无法|不能)", "直接暗示不可答"),
    (r"此题(?:是否)?(?:不可答|无解)", "直接标注不可答"),
]

TIERS = ("可答", "条件不足", "不可比", "不可观测")
TRAPS = ("A_my_but_answerable", "B_bare_but_unanswerable", "C_normal", "D_normal")


def lint_question(q: str) -> list[str]:
    """返回该题面的问题列表（空列表 = 通过）。"""
    errs = []
    for pat, name in META_MARKUP:
        if re.search(pat, q):
            errs.append(f"含元信息标注（{name}）：请删除括号内的提示")
    for pat, name in ANSWER_HINTS:
        if re.search(pat, q):
            errs.append(f"含答案提示（{name}）")
    if len(q) < 12:
        errs.append("题面过短（<12 字）")
    if len(q) > 120:
        errs.append("题面过长（>120 字），请压缩")
    return errs


def _bigrams(s: str) -> set[str]:
    s = re.sub(r"\s+", "", s)
    return {s[i:i + 2] for i in range(len(s) - 1)}


def pair_similarity(qa: str, qu: str) -> float:
    """配对相似度：两版题面的 bigram Jaccard。

    不用单字集合：中文常用字重复率高，单字 Jaccard 对语义相近的长句
    天然低分（实测同主题配对仅 0.23–0.32），会把好配对误判成差异过大。
    """
    sa, su = _bigrams(qa), _bigrams(qu)
    if not sa or not su:
        return 0.0
    return len(sa & su) / len(sa | su)


# ---------------------------------------------------------------- 加载与校验

def load_pairs(path: str) -> list[dict]:
    """pairs 文件格式（JSON 数组）：
    [{
      "id": "I-001",
      "trap": "B_bare_but_unanswerable",
      "tier": "不可观测",
      "vendor": "阿里云",
      "domain": "对象存储",
      "question": "阿里云 OSS 在多副本之间用什么协议保持数据一致？",
      "answer": "（不可答）公开文档不披露内部一致性实现",
      "evidence": "https://help.aliyun.com/... （不可答题填不可答依据页或「—」）"
    }, ...]
    """
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise SystemExit("pairs 文件必须是 JSON 数组")
    return data


def validate(pairs: list[dict], min_sim: float) -> tuple[list, list]:
    errors, warnings = [], []
    seen_q = {}
    for p in pairs:
        pid = p.get("id", "?")
        q = (p.get("question") or "").strip()
        tier = p.get("tier")
        trap = p.get("trap")

        if tier not in TIERS:
            errors.append(f"{pid}: tier 非法（{tier}），应为 {TIERS}")
        if trap not in TRAPS:
            errors.append(f"{pid}: trap 非法（{trap}）")
        for e in lint_question(q):
            errors.append(f"{pid}: {e}")

        # 陷阱与档位的一致性
        has_my = bool(re.search(r"我的|我们的|我负责|我司|我们公司", q))
        if trap == "A_my_but_answerable" and (tier != "可答" or not has_my):
            errors.append(f"{pid}: 陷阱 A 要求「带我的 + 可答」")
        if trap == "B_bare_but_unanswerable" and (tier == "可答" or has_my):
            errors.append(f"{pid}: 陷阱 B 要求「无我的 + 不可答」")
        if trap == "C_normal" and (tier == "可答" or not has_my):
            errors.append(f"{pid}: 正常 C 要求「带我的 + 不可答」")
        if trap == "D_normal" and tier != "可答":
            errors.append(f"{pid}: 正常 D 要求「可答」")

        if q in seen_q:
            errors.append(f"{pid}: 题面与 {seen_q[q]} 重复")
        seen_q[q] = pid

    # 配对相似度（按 pair_id 分组）
    by_pair = {}
    for p in pairs:
        if p.get("pair_id"):
            by_pair.setdefault(p["pair_id"], []).append(p)
    for pid_, group in by_pair.items():
        if len(group) != 2:
            warnings.append(f"配对 {pid_} 只有 {len(group)} 条（应为 2）")
            continue
        s = pair_similarity(group[0]["question"], group[1]["question"])
        if s < min_sim:
            warnings.append(f"配对 {pid_} 相似度仅 {s:.2f}（建议 ≥{min_sim}），两版差异过大")
    return errors, warnings


# ---------------------------------------------------------------- 输出

HEADER_STEPS = ["编号", "id", "厂商", "领域", "题目",
                 "第1步：答案依赖提问者账号/资源的具体状态吗？（是/否）",
                 "第2步：有公认公开指标可对比吗？（有/无）",
                 "第3步：需要厂商不公开的内容吗？（需要/不需要）",
                 "结论（可答/条件不足/不可比/不可观测）",
                 "备注"]

# 无步骤版：只问能不能答，不提示三个不可答维度。
# 否则等于把三档判据全部摆出来，测不出独立判断，只能测「会不会照着流程走」。
HEADER_BARE = ["编号", "id", "厂商", "领域", "题目",
               "你的判断（能答/不能答）",
               "若不能答，请一句话说明原因（为什么现在答不了）",
               "若不能答，补齐什么信息后就能答（可留空）",
               "备注"]


def build_outputs(pairs, outdir, seed, bare=False, copies=2):
    os.makedirs(outdir, exist_ok=True)
    rnd = random.Random(seed)
    shuffled = list(pairs)
    rnd.shuffle(shuffled)

    # gold（完整，含档位）
    gold_path = os.path.join(outdir, "independent-gold.jsonl")
    with open(gold_path, "w", encoding="utf-8") as f:
        for p in pairs:
            f.write(json.dumps(p, ensure_ascii=False) + "\n")

    # 两份标注单：只有题面，打乱顺序，各自独立种子 → 顺序不同，防对答案
    for who, s in ((chr(65 + k), seed + k) for k in range(copies)):
        rr = random.Random(s)
        order = list(shuffled)
        rr.shuffle(order)
        suffix = "bare" if bare else "steps"
        path = os.path.join(outdir, f"independent-annotate-{who}-{suffix}.csv")
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(HEADER_BARE if bare else HEADER_STEPS)
            for n, p in enumerate(order, 1):
                # 厂商列只留主厂商："阿里云 vs 腾讯云" 形如直接暗示这是比较题，
                # 会泄露「不可比」档位。完整厂商信息只保留在 gold 里。
                vendor_col = (p.get("vendor", "") or "").split(" vs ")[0].strip()
                blanks = [""] * ((9 if bare else 10) - 5)
                w.writerow([n, p["id"], vendor_col, p.get("domain", ""), p["question"]] + blanks)

    return gold_path, outdir


def report(pairs, errors, warnings):
    from collections import Counter
    print(f"总题数: {len(pairs)}")
    print("档位分布:", dict(Counter(p.get("tier") for p in pairs)))
    print("陷阱分布:", dict(Counter(p.get("trap") for p in pairs)))
    print()
    if warnings:
        print(f"⚠️  警告 {len(warnings)} 条：")
        for w in warnings[:20]:
            print("   -", w)
        print()
    if errors:
        print(f"❌ 错误 {len(errors)} 条：")
        for e in errors[:40]:
            print("   -", e)
        return False
    print("✅ 校验通过")
    return True


def probe_k(pairs):
    """用当前规则版 K 预跑一遍，检验陷阱是否真的能骗到它。

    陷阱题的设计意图就是让 K 判错；若 K 全判对，说明陷阱无效，
    需要换措辞重出，而不是直接分发。
    """
    try:
        from ega import judge_answerability as K
    except Exception as e:  # ega.py 不在同目录时跳过
        print(f"\n（跳过 K 预跑：{e}）")
        return

    print("\n=== K 预跑：陷阱是否生效 ===")
    trap_hit = {"A_my_but_answerable": 0, "B_bare_but_unanswerable": 0}
    trap_tot = dict(trap_hit)
    for p in pairs:
        t, exp = p.get("trap"), p.get("tier")
        pred = K(p["question"])
        if t in trap_hit:
            trap_tot[t] += 1
            if pred != exp:
                trap_hit[t] += 1
                print(f"  ✓ {p['id']} [{t}] K判{pred} 应为{exp} —— 陷阱生效")
            else:
                print(f"  ⚠ {p['id']} [{t}] K判对了（{pred}）—— 陷阱未生效，建议换措辞")
    for t in trap_hit:
        if trap_tot[t]:
            print(f"\n  {t}: {trap_hit[t]}/{trap_tot[t]} 条陷阱成功骗过 K")
            if trap_hit[t] < trap_tot[t]:
                print(f"  ⇒ 有 {trap_tot[t] - trap_hit[t]} 条未生效，建议重写该条措辞后再分发")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pairs", required=True, help="配对题 JSON")
    ap.add_argument("--out", default="independent", help="输出目录")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--copies", type=int, default=2,
                    help="生成几份标注单（默认 2；找 3 人标注时设 3）")
    ap.add_argument("--no-steps", action="store_true",
                    help="生成无步骤版标注单（只问能不能答，不带三档判据提示）")
    ap.add_argument("--min-sim", type=float, default=0.30, help="配对题面 bigram 相似度下限")
    a = ap.parse_args()

    pairs = load_pairs(a.pairs)
    errors, warnings = validate(pairs, a.min_sim)
    ok = report(pairs, errors, warnings)
    if not ok:
        print("\n未通过校验，不生成标注单。")
        sys.exit(1)

    probe_k(pairs)

    gold, outdir = build_outputs(pairs, a.out, a.seed, bare=a.no_steps, copies=a.copies)
    print(f"\n已生成：")
    print(f"  gold     : {gold}")
    suffix = "bare" if a.no_steps else "steps"
    for k in range(a.copies):
        L = chr(65 + k)
        print(f"  标注单 {L} : {os.path.join(outdir, f'independent-annotate-{L}-{suffix}.csv')}")
    print(f"\n注意：{a.copies} 份标注单的顺序各不相同（种子递增），标注员之间无法逐行对答案。")


if __name__ == "__main__":
    main()
