#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第 1 集 · 培养皿里的 662（纯标准库单文件版）

零第三方依赖，不依赖项目内任何文件。
复制本文件到本机运行 `python3 ep01_standalone.py`，或粘贴到任意在线 Python 解释器即可复现正片全部核心数字。

数据来源：R. Pearl, "The Growth of Population", Quart. Rev. Biol. 2 (1927): 532-548，
转录自 Giordano / Fox / Horton, *A First Course in Mathematical Modeling*, Fig 1.7 & 1.8。
"""
import math

T = list(range(19))
P = [
    9.6, 18.3, 29.0, 47.2, 71.1, 119.1, 174.6, 257.3, 350.7, 441.0,
    513.3, 559.7, 594.8, 629.4, 640.8, 651.1, 655.9, 659.6, 661.8,
]
N_FIT = 8
K = 665.0  # 教材 Figure 1.8 估计的承载力上限（不是观测值）


def ols(xs, ys):
    """一元线性最小二乘 y = a + b*x。"""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return my - b * mx, b


def main():
    # 1. 只看前 8 小时，拟合指数模型 p(t) = A * e^(b*t)
    a, b = ols(T[:N_FIT], [math.log(v) for v in P[:N_FIT]])
    A = math.exp(a)
    doubling_h = math.log(2) / b
    pred18 = A * math.exp(b * T[-1])
    actual18 = P[-1]
    overshoot = pred18 / actual18

    # 2. 每小时增量 Δp = p_{t+1} - p_t
    growth = [round(P[i + 1] - P[i], 1) for i in range(len(P) - 1)]
    peak_val = max(growth)
    peak_idx = growth.index(peak_val)

    # 3. 补回承载力 K=665，对 logit(p/K) 做线性回归
    pts = [(ti, math.log(pi / (K - pi))) for ti, pi in zip(T, P) if pi < 0.95 * K]
    la, lb = ols([x for x, _ in pts], [y for _, y in pts])
    logi18 = K / (1 + math.exp(-(la + lb * T[-1])))
    logi_err = logi18 - actual18

    print(f"=== 第 1 集 · 培养皿里的 662（共 {len(P)} 个观测点，t = 0..18 小时）===")
    print(f"前 {N_FIT} 点拟合：p(t) = {A:.3f} * e^({b:.4f} t)")
    print(f"翻倍时间：每 {doubling_h:.2f} 小时翻一倍")
    print(f"外推到第 18 小时：预测 {pred18:,.0f}（精确 {pred18:,.1f}），实测 {actual18:.1f}，偏了 {overshoot:.1f} 倍")
    print(f"每小时增量 Δp：首 {growth[0]:.1f}（t=0→1）→ 峰值 {peak_val:.1f}（t={peak_idx}→{peak_idx + 1}）→ 尾 {growth[-1]:.1f}（t=17→18）")
    print(f"logistic(K={K:.0f}) 在第 18 小时：{logi18:.1f}，实测 {actual18:.1f}，误差 {logi_err:+.1f}")


if __name__ == "__main__":
    main()
