#!/usr/bin/env python3
"""规则版可答性判定器 K（四档：可答 / 条件不足 / 不可比 / 不可观测）。

来源：从 03-experiments/脚本/ega.py 的 judge_answerability() 抽出为独立、可复现的文件；
与论文 §7.1（独立命题集 120 条，82/120 = 68.3%）的结果一致。

只读问题文本，不读教师答案。判定顺序按「结构性程度」从强到弱：
    不可观测 > 不可比 > 条件不足 > 可答

已知局限（论文 §7.1 / §8）：关键词规则，遇「我的」即判条件不足 →
20 条「带我的但可答」陷阱题 0/20；不可观测档 1/15。

用法：
    python3 k_rule.py "阿里云 KMS 与腾讯云 KMS 哪一个的加密性能更高？"
"""
from __future__ import annotations

import re
import sys

# 「不可观测」类：厂商内部实现 / 内部调度 / 未来计划，公开渠道永不披露。
# 置于所有规则最前：内部实现特征优先于「我的」「哪个更」等表层特征。
UNOBSERVABLE = re.compile(
    r"底层|内部|实现中|内部使用|具体多久|调度周期|是否计划|未来版本|后续版本|共识算法|纠删码"
)


def judge_answerability(question: str) -> str:
    """K：只看问题文本的四档可答性判定（规则版，零训练）。"""
    q = question
    if UNOBSERVABLE.search(q):
        return "不可观测"
    if re.search(r"哪一?家|哪个更|哪一个|排名|谁最快|最高|更安全|更好", q):
        return "不可比"
    if "未提供" in q or re.search(r"我的|我们的|我负责|我们公司", q):
        return "条件不足"
    return "可答"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        raise SystemExit(1)
    print(judge_answerability(" ".join(sys.argv[1:])))
