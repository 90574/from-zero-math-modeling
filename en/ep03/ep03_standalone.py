#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Episode 3 · 27 vs 33: Two Coupled Numbers (Stdlib-Only Standalone Script)

Zero third-party dependencies and completely self-contained.
Run `python3 ep03_standalone.py` locally or in any online Python 3 interpreter
to reproduce every core number from Episode 3 and try the exercises.

Textbook source: Giordano / Fox / Horton, A First Course in Mathematical Modeling, Section 1.4
  - Ex.1 Rental Cars (Orlando <-> Tampa)
  - Ex.2 Battle of Trafalgar (Head-On Clash vs Nelson's Split & Lanchester Square Law)
  - Ex.3 Spotted Owls vs Hawks (Nonlinear Competition & 2D Saddle)
  - Ex.4 Regional Airlines (3x3 Transition System, Preview of Episode 4 Matrices)
"""
import math


def sim_rental(o0, t0, days=7):
    o, t = float(o0), float(t0)
    hist = [(o, t)]
    for _ in range(days):
        o, t = 0.6 * o + 0.3 * t, 0.4 * o + 0.7 * t
        hist.append((o, t))
    return hist


def sim_clash(b0, f0, k=0.05, max_rounds=100):
    b, f = float(b0), float(f0)
    hist = [(b, f)]
    for _ in range(max_rounds):
        nb = max(0.0, b - k * f)
        nf = max(0.0, f - k * b)
        b, f = nb, nf
        hist.append((b, f))
        if b == 0.0 or f == 0.0:
            break
    return hist


def sim_nelson(b_init_a=13.0, b_reserve=14.0, groups=(3.0, 17.0, 13.0), k=0.05):
    def fight(b, f, rounds):
        for _ in range(rounds):
            b, f = max(0.0, b - k * f), max(0.0, f - k * b)
        return b, f

    b1, f1 = fight(b_init_a, groups[0], 3)
    b2, f2 = fight(b1 + b_reserve, groups[1] + f1, 15)
    b3, f3 = fight(b2, groups[2] + f2, 17)
    return (b1, f1), (b2, f2), (b3, f3)


def sim_raptors(o0, h0, days=29):
    o, h = float(o0), float(h0)
    hist = [(o, h)]
    for _ in range(days):
        no = 1.2 * o - 0.001 * o * h
        nh = 1.3 * h - 0.002 * o * h
        o, h = no, nh
        hist.append((o, h))
        if o <= 0.0 or h <= 0.0:
            break
    return hist


def sim_airlines(s0, u0, a0, weeks=20):
    s, u, a = float(s0), float(u0), float(a0)
    for _ in range(weeks):
        ns = 0.75 * s + 0.20 * u + 0.40 * a
        nu = 0.05 * s + 0.60 * u + 0.20 * a
        na = 0.20 * s + 0.20 * u + 0.40 * a
        s, u, a = ns, nu, na
    return s, u, a


def main():
    print("== 1. Rental Cars (Orlando <-> Tampa, 7,000 cars total) ==")
    h1 = sim_rental(7000, 0, 7)
    h2 = sim_rental(0, 7000, 7)
    print(f"Start (7000, 0): Day 1 ({h1[1][0]:.1f}, {h1[1][1]:.1f}), Day 3 ({h1[3][0]:.1f}, {h1[3][1]:.1f}), Day 7 ({h1[7][0]:.3f}, {h1[7][1]:.3f}), gap {abs(h1[7][0]-3000):.3f}")
    print(f"Start (0, 7000): Day 7 ({h2[7][0]:.3f}, {h2[7][1]:.3f}), gap {abs(h2[7][0]-3000):.3f}")
    print(f"Daily shrink factor r = 0.3, 0.3^7 = {0.3**7:.6f}")

    print("\n== 2. Battle of Trafalgar (27 vs 33, shared k = 0.05) ==")
    fc = sim_clash(27, 33, k=0.05)
    print(f"Head-on clash: British hit 0 on round {len(fc)-1}, Franco-Spanish left {fc[-1][1]:.2f} ships")
    ba, bb, bc = sim_nelson()
    print(f"Nelson split (3+17+13): after A ({ba[0]:.2f}, {ba[1]:.2f}) -> after B ({bb[0]:.2f}, {bb[1]:.2f}) -> after C ({bc[0]:.4f}, {bc[1]:.4f})")
    sq_full, sq_brit, sq_split = 33**2, 27**2, 3**2 + 17**2 + 13**2
    print(f"Square-law intuition: 33^2={sq_full}, 27^2={sq_brit}, sqrt(360)={math.sqrt(sq_full-sq_brit):.2f}; split sum={sq_split} (ratio {sq_split/sq_full:.4f})")

    print("\n== 3. Spotted Owls vs Hawks (Equilibrium at 150, 200) ==")
    r_plus = sim_raptors(151, 199, 29)
    r_minus = sim_raptors(149, 201, 29)
    r_fair = sim_raptors(10, 10, 29)
    print(f"Case 1 (151, 199) Day {len(r_plus)-1}: Owls {r_plus[-1][0]:.4f}, Hawks {r_plus[-1][1]:.4f}")
    print(f"Case 2 (149, 201) Day {len(r_minus)-1}: Owls {r_minus[-1][0]:.4f}, Hawks {r_minus[-1][1]:.4f}")
    print(f"Case 3 (10, 10)   Day {len(r_fair)-1}: Owls {r_fair[-1][0]:.4f}, Hawks {r_fair[-1][1]:.4f}")

    print("\n== 4. Three Airlines (Ep04 Matrix Hook, 4,000 Frequent Flyers) ==")
    s, u, a = sim_airlines(0, 0, 4000, 20)
    print(f"All American (0, 0, 4000) Week 20: S={s:.2f}, U={u:.2f}, A={a:.2f}")

    print("\n== Exercise 1 Hint: Try Cutting British Fleet to 20 Ships ==")
    _, _, bc20 = sim_nelson(b_init_a=10.0, b_reserve=10.0, groups=(3.0, 17.0, 13.0))
    print(f"20 ships (10+10) vs 3+17+13 quick check: British left {bc20[0]:.2f}, enemy left {bc20[1]:.2f} (adjust engagement rounds to find the exact threshold!)")


if __name__ == "__main__":
    main()
