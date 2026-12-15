#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Episode 1 · 662 in a Petri Dish (Stdlib-Only Standalone Script)

Zero third-party dependencies; does not rely on any external project files.
Run locally with `python3 ep01_standalone.py` or paste into any online Python
interpreter to reproduce every core number from Episode 1.

Data source: R. Pearl, "The Growth of Population", Quart. Rev. Biol. 2 (1927): 532-548,
transcribed from Giordano / Fox / Horton, *A First Course in Mathematical Modeling*, Fig 1.7 & 1.8.
"""
import math

T = list(range(19))
P = [
    9.6, 18.3, 29.0, 47.2, 71.1, 119.1, 174.6, 257.3, 350.7, 441.0,
    513.3, 559.7, 594.8, 629.4, 640.8, 651.1, 655.9, 659.6, 661.8,
]
N_FIT = 8
K = 665.0  # Carrying capacity estimated in Figure 1.8 (not a measured value)


def ols(xs, ys):
    """Simple linear least squares y = a + b*x."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return my - b * mx, b


def main():
    # 1. Fit an exponential model p(t) = A * e^(b*t) using only the first 8 points
    a, b = ols(T[:N_FIT], [math.log(v) for v in P[:N_FIT]])
    A = math.exp(a)
    doubling_h = math.log(2) / b
    pred18 = A * math.exp(b * T[-1])
    actual18 = P[-1]
    overshoot = pred18 / actual18

    # 2. Hourly growth increments Δp = p_{t+1} - p_t
    growth = [round(P[i + 1] - P[i], 1) for i in range(len(P) - 1)]
    peak_val = max(growth)
    peak_idx = growth.index(peak_val)

    # 3. Put carrying capacity K=665 back in and fit logit(p/K) linearly
    pts = [(ti, math.log(pi / (K - pi))) for ti, pi in zip(T, P) if pi < 0.95 * K]
    la, lb = ols([x for x, _ in pts], [y for _, y in pts])
    logi18 = K / (1 + math.exp(-(la + lb * T[-1])))
    logi_err = logi18 - actual18

    print(f"=== Episode 1 · 662 in a Petri Dish ({len(P)} observations, t = 0..18 h) ===")
    print(f"First {N_FIT}-point fit: p(t) = {A:.3f} * e^({b:.4f} t)")
    print(f"Doubling time: every {doubling_h:.2f} hours")
    print(f"Extrapolated to hour 18: predicted {pred18:,.0f} (exact {pred18:,.1f}) vs actual {actual18:.1f} ({overshoot:.1f}x overshoot)")
    print(f"Hourly growth Δp: start {growth[0]:.1f} (t=0->1) -> peak {peak_val:.1f} (t={peak_idx}->{peak_idx + 1}) -> end {growth[-1]:.1f} (t=17->18)")
    print(f"Logistic (K={K:.0f}) at hour 18: {logi18:.1f} vs actual {actual18:.1f} (error {logi_err:+.1f})")


if __name__ == "__main__":
    main()
