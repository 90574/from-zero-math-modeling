#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Episode 4 · From 3 Airlines to Google PageRank: Vectors & Matrices (Zero-Dependency Standalone Script)

Pure Python 3 standard library — no external packages or project files required.
Run `python3 ep04_standalone.py` to reproduce every number from Episode 4 and test the thought experiments.

Sources:
  - Giordano / Fox / Horton, A First Course in Mathematical Modeling, Ch 1.4 Ex.4 (3 Airlines)
  - David Austin, Understanding Linear Algebra, Section 4.5 (Google PageRank: 3-page / 8-page web, spider trap, 0.85 teleport)
"""


def mat_vec(A, x):
    return [sum(A[i][j] * x[j] for j in range(len(x))) for i in range(len(A))]


def mat_mul(A, B):
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mat_pow(A, k):
    n = len(A)
    res = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    base = [row[:] for row in A]
    while k > 0:
        if k & 1:
            res = mat_mul(res, base)
        base = mat_mul(base, base)
        k >>= 1
    return res


def build_link_matrix(edges, n):
    G = [[0.0] * n for _ in range(n)]
    for src, targets in edges.items():
        w = 1.0 / len(targets)
        for dst in targets:
            G[dst - 1][src - 1] = w
    return G


def google_matrix(G, alpha=0.85):
    n = len(G)
    tele = (1.0 - alpha) / n
    return [[alpha * G[i][j] + tele for j in range(n)] for i in range(n)]


def power_iter(M, x0, steps):
    x = list(x0)
    hist = {0: x[:]}
    for s in range(1, steps + 1):
        x = mat_vec(M, x)
        if s in (1, 2, 3, 5, 10, 20, 30, 50, 100):
            hist[s] = x[:]
    return hist


def main():
    print("== 1. Three Rival Airlines (4,000 Frequent Flyers, Column View) ==")
    A = [
        [0.75, 0.20, 0.40],
        [0.05, 0.60, 0.20],
        [0.20, 0.20, 0.40],
    ]
    h_am = power_iter(A, [0.0, 0.0, 4000.0], 20)
    print(f"Week 1: [{h_am[1][0]:.0f}, {h_am[1][1]:.0f}, {h_am[1][2]:.0f}]")
    print(f"Week 2: [{h_am[2][0]:.0f}, {h_am[2][1]:.0f}, {h_am[2][2]:.0f}]")
    print(f"Week 3: [{h_am[3][0]:.0f}, {h_am[3][1]:.0f}, {h_am[3][2]:.0f}]")
    print(f"Week 20 steady state: [{h_am[20][0]:.2f}, {h_am[20][1]:.2f}, {h_am[20][2]:.2f}]")
    A20 = mat_pow(A, 20)
    print(f"A^20 Col 1: [{A20[0][0]:.4f}, {A20[1][0]:.4f}, {A20[2][0]:.4f}]")

    print("\n== 2. Tiny 3-Page Web (Tied in Raw Links, Separated by PageRank) ==")
    edges3 = {1: [2, 3], 2: [1], 3: [1, 2]}
    G3 = build_link_matrix(edges3, 3)
    h3 = power_iter(G3, [1 / 3] * 3, 50)
    print(f"3-page steady state: P1={h3[50][0]*100:.2f}%, P2={h3[50][1]*100:.2f}%, P3={h3[50][2]*100:.2f}%")

    print("\n== 3. 8-Page Web (16 Directed Edges) ==")
    edges8 = {
        1: [2, 3], 2: [4], 3: [2, 5], 4: [2, 6],
        5: [6, 7, 8], 6: [8], 7: [1, 5, 8], 8: [6, 7],
    }
    G8 = build_link_matrix(edges8, 8)
    s8 = power_iter(G8, [1 / 8] * 8, 100)[100]
    ratio = s8[7] / s8[1]
    print(
        f"8-page steady state: P8={s8[7]*100:.2f}%, P6={s8[5]*100:.2f}%, "
        f"P7={s8[6]*100:.2f}%, P2={s8[1]*100:.2f}%, P4={s8[3]*100:.2f}% (P8/P2={ratio:.2f}x)"
    )

    print("\n== 4. Cut Edge 7->1: Spider Trap (Black Hole Swallows 100%) ==")
    edges8_broken = dict(edges8)
    edges8_broken[7] = [5, 8]
    Gb = build_link_matrix(edges8_broken, 8)
    hb = power_iter(Gb, [1 / 8] * 8, 100)
    left20 = sum(hb[20][:4]) * 100
    print(f"Step 5: P1={hb[5][0]*100:.2f}%, P3={hb[5][2]*100:.2f}%")
    print(f"Step 20 left half {1,2,3,4} sum: {left20:.3f}%")
    print(
        f"Step 50 right half: P5={hb[50][4]*100:.0f}%, P6={hb[50][5]*100:.0f}%, "
        f"P7={hb[50][6]*100:.0f}%, P8={hb[50][7]*100:.0f}%"
    )

    print("\n== 5. Google's 0.85 Random Teleport Fix (G' = 0.85 G + 0.15 H) ==")
    Gp = google_matrix(Gb, alpha=0.85)
    min_entry = min(min(row) for row in Gp)
    hg = power_iter(Gp, [1 / 8] * 8, 100)
    sg = hg[100]
    gap20 = max(abs(hg[20][i] - sg[i]) for i in range(8))
    left_g = sum(sg[:4]) * 100
    print(f"min(G')={min_entry:.5f}, Step 20 max error={gap20:.5f}, left half recovered={left_g:.2f}%")
    print(
        f"Top 4 after fix: P8={sg[7]*100:.2f}%, P6={sg[5]*100:.2f}%, "
        f"P7={sg[6]*100:.2f}%, P5={sg[4]*100:.2f}%"
    )

    print("\n== Thought Experiment #1: Tuning alpha = 0.50 vs 0.85 vs 0.99 ==")
    for alpha in (0.50, 0.85, 0.99):
        s_a = power_iter(google_matrix(Gb, alpha=alpha), [1 / 8] * 8, 100)[100]
        print(f"  alpha={alpha:.2f} -> P8={s_a[7]*100:.2f}%, P1={s_a[0]*100:.2f}%")


if __name__ == "__main__":
    main()
