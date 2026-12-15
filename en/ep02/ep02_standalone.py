#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Episode 2 · Straightening the Curve (Stdlib-Only Standalone Script)

Zero third-party dependencies; does not rely on any external project files.
Run locally with `python3 ep02_standalone.py` or paste into any online Python
interpreter to reproduce every core number from Episode 2.

Data sources:
  1. Yeast growth (Pearl 1927, 19 points): Giordano / Fox / Horton, Ch 1.2 Fig 1.7–1.10
  2. Digoxin single-dose decay & daily dosing: Giordano Ch 1.2 Table 1.2 & Ch 1.3 Example 3 (Fig 1.18)
  3. Retirement annuity equilibrium & 20-year depletion: Giordano Ch 1.3 Example 4 (Fig 1.19) & Example 6
"""

# ── 1. Pearl 1927 Yeast Data ─────────────────────────────────────────────────
T = list(range(19))
P = [
    9.6, 18.3, 29.0, 47.2, 71.1, 119.1, 174.6, 257.3, 350.7, 441.0,
    513.3, 559.7, 594.8, 629.4, 640.8, 651.1, 655.9, 659.6, 661.8,
]
K = 665.0
K_BRAKE_BOOK = 0.00082

# ── 2. Digoxin Single-Dose Decay (Table 1.2) ─────────────────────────────────
DIG_A = [0.500, 0.345, 0.238, 0.164, 0.113, 0.078, 0.054, 0.037, 0.026]


def ols(xs, ys):
    """Simple linear least squares y = a + b*x; returns (a, b, R^2)."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    a = my - b * mx
    ss_res = sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ys))
    ss_tot = sum((y - my) ** 2 for y in ys)
    return a, b, 1.0 - ss_res / ss_tot


def ols_origin(xs, ys):
    """Best-fit line through the origin y = k*x; returns (k, R^2)."""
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

    print("== 1. Yeast: Dropping the Time Axis & Straightening the Arch ==")
    k_early, _ = ols_origin(p_cur[:7], dp[:7])
    peak_i = max(range(18), key=lambda i: dp[i])
    print(f"First 8 points (7 increments) slope through origin: k = {k_early:.4f} (textbook: 0.5)")
    print(f"Peak n={peak_i}: p={p_cur[peak_i]}, Δp={dp[peak_i]}; Final n=17: p={p_cur[-1]}, Δp={dp[-1]}")

    _, _, r2_rel_trim = ols(p_cur[1:], rel[1:])
    print(f"Straightening A (Δp/p vs p): first={rel[0]*100:.2f}%, second={rel[1]*100:.2f}%, last={rel[-1]*100:.2f}%; R^2 (excluding n=0) = {r2_rel_trim:.4f}")

    k_brake_ols, r2_brake_ols = ols_origin(prod, dp)
    r2_brake_book = r2_origin(prod, dp, K_BRAKE_BOOK)
    print(f"Straightening B (Δp vs p(665-p)): rightmost n=8 ({prod[8]:.2f}, {dp[8]}) -> k_book = {K_BRAKE_BOOK:.5f} (R^2={r2_brake_book:.4f}), k_ols = {k_brake_ols:.5f} (R^2={r2_brake_ols:.4f})")

    sim = iter_yeast(P[0], K_BRAKE_BOOK, K, 18)
    print(f"Discrete iteration first 4 steps: {' -> '.join(f'{v:.1f}' for v in sim[:4])}")
    print(f"Hour 18 iterated: {sim[18]:.1f} vs actual {P[18]:.1f} (error {sim[18] - P[18]:+.1f})")
    print(f"Hour 9 lag: iterated {sim[9]:.1f} vs actual {P[9]:.1f} (diff {sim[9] - P[9]:+.1f})")

    print("\n== 2. Digoxin: Stable Equilibrium (|r| < 1, Bottom of a Bowl) ==")
    dig_da = [round(DIG_A[i + 1] - DIG_A[i], 3) for i in range(8)]
    dig_k, _ = ols_origin(DIG_A[:-1], dig_da)
    print(f"Single-dose decay (Table 1.2): 0.500 -> 0.026 mg, slope through origin k = {dig_k:.4f} (textbook: -0.31)")
    dig_eq = 0.1 / (1.0 - 0.5)
    low_d = iter_linear(0.1, 0.5, 0.1, 15)
    high_d = iter_linear(0.3, 0.5, 0.1, 15)
    print(f"r=0.5, b=0.1 equilibrium a* = {dig_eq:.1f} mg")
    print(f"Day 7 deviation: {abs(low_d[7] - dig_eq):.6f} mg (1/128 of initial 0.1)")
    print(f"Day 15: low start {low_d[15]:.6f} / high start {high_d[15]:.6f}")

    print("\n== 3. Retirement Annuity: Unstable Equilibrium (|r| > 1, Top of a Hill) ==")
    r_ann, b_ann = 1.01, -1000.0
    ann_eq = b_ann / (1.0 - r_ann)
    low_a = iter_linear(90000.0, r_ann, b_ann, 240)
    high_a = iter_linear(110000.0, r_ann, b_ann, 240)
    dep_m = next(i for i, v in enumerate(low_a) if v <= 0)
    exact_20y = ann_eq * (1.0 - r_ann ** (-240))
    print(f"r=1.01, b=-1000 equilibrium a* = {ann_eq:,.0f}")
    print(f"Starting at 110,000 after 20 years (240 months): {high_a[240]:,.2f}")
    print(f"Starting at 90,000: month 231 balance {low_a[231]:.2f}, month {dep_m} ({dep_m/12:.2f} yrs) hits {low_a[dep_m]:.2f}")
    print(f"Exact threshold to last 20 years: {exact_20y:,.2f}")

    print("\n== 4. Preview of Episode 3 Bridge Exercises ==")
    # Exercise 2: Inflation-adjusted retirement annuity (first 3 months)
    a, w = 100000.0, 1000.0
    print("Exercise 2 (Inflation-adjusted annuity, a0=100,000, w0=1,000, +0.2%/month) first 3 months:")
    for m in range(1, 4):
        a = 1.01 * a - w
        w = 1.002 * w
        print(f"  End of month {m}: balance = {a:,.2f} (next withdrawal = {w:,.2f})")


if __name__ == "__main__":
    main()
