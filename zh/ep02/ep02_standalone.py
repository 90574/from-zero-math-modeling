#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第 2 集 · 把弯弓拍直（纯标准库单文件版）

零第三方依赖，不依赖项目内任何文件。
复制本文件到本机运行 `python3 ep02_standalone.py`，或粘贴到任意在线 Python 解释器即可复现正片全部核心数字。

数据来源：
  1. 酵母生长（Pearl 1927，19 点）：Giordano / Fox / Horton, Ch 1.2 Fig 1.7–1.10
  2. 地高辛血药衰减与每日给药：Giordano Ch 1.2 Table 1.2 & Ch 1.3 Example 3 (Fig 1.18)
  3. 退休年金平衡点与 20 年耗尽：Giordano Ch 1.3 Example 4 (Fig 1.19) & Example 6
"""

# ── 1. Pearl 1927 酵母数据 ───────────────────────────────────────────────────
T = list(range(19))
P = [
    9.6, 18.3, 29.0, 47.2, 71.1, 119.1, 174.6, 257.3, 350.7, 441.0,
    513.3, 559.7, 594.8, 629.4, 640.8, 651.1, 655.9, 659.6, 661.8,
]
K = 665.0
K_BRAKE_BOOK = 0.00082

# ── 2. 地高辛单次服药衰减（Table 1.2）────────────────────────────────────────
DIG_A = [0.500, 0.345, 0.238, 0.164, 0.113, 0.078, 0.054, 0.037, 0.026]


def ols(xs, ys):
    """一元线性最小二乘 y = a + b*x，返回 (a, b, R^2)。"""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    a = my - b * mx
    ss_res = sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ys))
    ss_tot = sum((y - my) ** 2 for y in ys)
    return a, b, 1.0 - ss_res / ss_tot


def ols_origin(xs, ys):
    """过原点最佳直线 y = k*x，返回 (k, R^2)。"""
    k = sum(x * y for x, y in zip(xs, ys)) / sum(x * x for x in xs)
    my = sum(ys) / len(ys)
    ss_res = sum((y - k * x) ** 2 for x, y in zip(xs, ys))
    ss_tot = sum((y - my) ** 2 for y in ys)
    return k, 1.0 - ss_res / ss_tot


def r2_origin(xs, ys, k):
    my = sum(ys) / len(ys)
    ss_res = sum((y - k * x) ** 2 for x, y in zip(xs, ys))
    ss_tot = sum((y - my) ** 2 for y in ys)
    return 1.0 - ss_res / ss_tot


def iter_yeast(p0, k, cap, steps):
    seq = [p0]
    for _ in range(steps):
        p = seq[-1]
        seq.append(p + k * p * (cap - p))
    return seq


def iter_linear(a0, r, b, steps):
    seq = [a0]
    for _ in range(steps):
        seq.append(r * seq[-1] + b)
    return seq


def main():
    p_cur = P[:-1]
    dp = [round(P[i + 1] - P[i], 1) for i in range(18)]
    rel = [d / p for p, d in zip(p_cur, dp)]
    prod = [p * (K - p) for p in p_cur]

    print("══ 1. 酵母：扔掉时间轴 & 把弯弓拍直 ══")
    k_early, _ = ols_origin(p_cur[:7], dp[:7])
    peak_i = max(range(18), key=lambda i: dp[i])
    print(f"前 8 点（7 个增量）过原点斜率: k = {k_early:.4f} (教材取 0.5)")
    print(f"峰值 n={peak_i}: p={p_cur[peak_i]}, Δp={dp[peak_i]}；尾值 n=17: p={p_cur[-1]}, Δp={dp[-1]}")

    _, _, r2_rel_trim = ols(p_cur[1:], rel[1:])
    print(f"拍直 A（Δp/p vs p）：首={rel[0]*100:.2f}%, 次={rel[1]*100:.2f}%, 尾={rel[-1]*100:.2f}%；去 n=0 贴合度 R^2 = {r2_rel_trim:.4f}")

    k_brake_ols, r2_brake_ols = ols_origin(prod, dp)
    r2_brake_book = r2_origin(prod, dp, K_BRAKE_BOOK)
    print(f"拍直 B（Δp vs p(665-p)）：n=8 最右端 ({prod[8]:.2f}, {dp[8]}) -> k_book = {K_BRAKE_BOOK:.5f} (R^2={r2_brake_book:.4f}), k_ols = {k_brake_ols:.5f} (R^2={r2_brake_ols:.4f})")

    sim = iter_yeast(P[0], K_BRAKE_BOOK, K, 18)
    print(f"数值滚雪球前 4 步: {' -> '.join(f'{v:.1f}' for v in sim[:4])}")
    print(f"第 18 小时递推: {sim[18]:.1f} vs 实测 {P[18]:.1f}（误差 {sim[18] - P[18]:+.1f}）")
    print(f"第 9 小时滞后: 递推 {sim[9]:.1f} vs 实测 {P[9]:.1f}（差 {sim[9] - P[9]:+.1f}）")

    print("\n══ 2. 地高辛：|r| < 1 的稳定平衡（碗底） ══")
    dig_da = [round(DIG_A[i + 1] - DIG_A[i], 3) for i in range(8)]
    dig_k, _ = ols_origin(DIG_A[:-1], dig_da)
    print(f"单次服药衰减（Table 1.2）：0.500 -> 0.026 mg，过原点斜率 k = {dig_k:.4f} (教材 -0.31)")
    dig_eq = 0.1 / (1.0 - 0.5)
    low_d = iter_linear(0.1, 0.5, 0.1, 15)
    high_d = iter_linear(0.3, 0.5, 0.1, 15)
    print(f"r=0.5, b=0.1 平衡点 a* = {dig_eq:.1f} mg")
    print(f"第 7 天偏差: {abs(low_d[7] - dig_eq):.6f} mg (首日 0.1 的 1/128)")
    print(f"第 15 天: 低组 {low_d[15]:.6f} / 高组 {high_d[15]:.6f}")

    print("\n══ 3. 退休年金：|r| > 1 的不稳定平衡（山顶） ══")
    r_ann, b_ann = 1.01, -1000.0
    ann_eq = b_ann / (1.0 - r_ann)
    low_a = iter_linear(90000.0, r_ann, b_ann, 240)
    high_a = iter_linear(110000.0, r_ann, b_ann, 240)
    dep_m = next(i for i, v in enumerate(low_a) if v <= 0)
    exact_20y = ann_eq * (1.0 - r_ann ** (-240))
    print(f"r=1.01, b=-1000 平衡点 a* = {ann_eq:,.0f} 元")
    print(f"11 万起步 20 年(240月)后: {high_a[240]:,.2f} 元")
    print(f"9 万起步: 第 231 月余 {low_a[231]:.2f} 元，第 {dep_m} 月({dep_m/12:.2f}年)变成 {low_a[dep_m]:.2f} 元")
    print(f"刚好花满 20 年精确门槛: {exact_20y:,.2f} 元")

    print("\n══ 4. 衔接 Ep03 的 3 道思考题提示 ══")
    # 题 2：通胀版退休年金前 3 个月
    a, w = 100000.0, 1000.0
    print("思考题 2（通胀年金，a0=100,000, w0=1,000, 月通胀 0.2%）前 3 月：")
    for m in range(1, 4):
        a = 1.01 * a - w
        w = 1.002 * w
        print(f"  第 {m} 月末余额 = {a:,.2f} 元（下月取款 {w:,.2f} 元）")


if __name__ == "__main__":
    main()
