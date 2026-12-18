#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第 4 集 · 从三家航司到谷歌 PageRank：矩阵就是收纳盒（纯标准库单文件版）

零第三方依赖，不依赖项目内任何文件。
复制本文件到本机运行 `python3 ep04_standalone.py`，即可复现正片全部核心数字并体验两道评论区实验。

来源：
  - Giordano / Fox / Horton, A First Course in Mathematical Modeling, Ch 1.4 Ex.4 (三家航司)
  - David Austin, Understanding Linear Algebra, Section 4.5 (Google PageRank 3 页网 / 8 页网 / 蜘蛛陷阱 / 0.85 传送门)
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
    print("══ 1. 三家航空公司（4,000 常旅客，列向量线性组合）══")
    A = [
        [0.75, 0.20, 0.40],
        [0.05, 0.60, 0.20],
        [0.20, 0.20, 0.40],
    ]
    h_am = power_iter(A, [0.0, 0.0, 4000.0], 20)
    print(f"第 1 周: [{h_am[1][0]:.0f}, {h_am[1][1]:.0f}, {h_am[1][2]:.0f}]")
    print(f"第 2 周: [{h_am[2][0]:.0f}, {h_am[2][1]:.0f}, {h_am[2][2]:.0f}]")
    print(f"第 3 周: [{h_am[3][0]:.0f}, {h_am[3][1]:.0f}, {h_am[3][2]:.0f}]")
    print(f"第 20 周稳态: [{h_am[20][0]:.2f}, {h_am[20][1]:.2f}, {h_am[20][2]:.2f}]")
    A20 = mat_pow(A, 20)
    print(f"A^20 第 1 列: [{A20[0][0]:.4f}, {A20[1][0]:.4f}, {A20[2][0]:.4f}]")

    print("\n══ 2. 3 页迷你网（入链平手，稳态分高下）══")
    edges3 = {1: [2, 3], 2: [1], 3: [1, 2]}
    G3 = build_link_matrix(edges3, 3)
    h3 = power_iter(G3, [1 / 3] * 3, 50)
    print(f"3 页稳态: P1={h3[50][0]*100:.2f}%, P2={h3[50][1]*100:.2f}%, P3={h3[50][2]*100:.2f}%")

    print("\n══ 3. 8 页小互联网（16 条有向边）══")
    edges8 = {
        1: [2, 3], 2: [4], 3: [2, 5], 4: [2, 6],
        5: [6, 7, 8], 6: [8], 7: [1, 5, 8], 8: [6, 7],
    }
    G8 = build_link_matrix(edges8, 8)
    h8 = power_iter(G8, [1 / 8] * 8, 100)
    s8 = h8[100]
    ratio = s8[7] / s8[1]
    print(
        f"8 页稳态: P8={s8[7]*100:.2f}%, P6={s8[5]*100:.2f}%, "
        f"P7={s8[6]*100:.2f}%, P2={s8[1]*100:.2f}%, P4={s8[3]*100:.2f}% (P8/P2={ratio:.2f}x)"
    )

    print("\n══ 4. 删掉 7→1 一条边：蜘蛛陷阱（黑洞独吞 100%）══")
    edges8_broken = dict(edges8)
    edges8_broken[7] = [5, 8]
    Gb = build_link_matrix(edges8_broken, 8)
    hb = power_iter(Gb, [1 / 8] * 8, 100)
    left20 = sum(hb[20][:4]) * 100
    print(f"断边第 5 步: P1={hb[5][0]*100:.2f}%, P3={hb[5][2]*100:.2f}%")
    print(f"断边第 20 步左半边之和: {left20:.3f}%")
    print(
        f"断边第 50 步右半边: P5={hb[50][4]*100:.0f}%, P6={hb[50][5]*100:.0f}%, "
        f"P7={hb[50][6]*100:.0f}%, P8={hb[50][7]*100:.0f}%"
    )

    print("\n══ 5. 谷歌 0.85 随机传送门修复（G' = 0.85 G + 0.15 H）══")
    Gp = google_matrix(Gb, alpha=0.85)
    min_entry = min(min(row) for row in Gp)
    hg = power_iter(Gp, [1 / 8] * 8, 100)
    sg = hg[100]
    gap20 = max(abs(hg[20][i] - sg[i]) for i in range(8))
    left_g = sum(sg[:4]) * 100
    print(f"G' 最小元素: {min_entry:.5f}, 第 20 步误差: {gap20:.5f}, 左半边回升: {left_g:.2f}%")
    print(
        f"修复稳态前四: P8={sg[7]*100:.2f}%, P6={sg[5]*100:.2f}%, "
        f"P7={sg[6]*100:.2f}%, P5={sg[4]*100:.2f}%"
    )

    print("\n══ 思考题 1：把 α 调成 0.50 vs 0.85 vs 0.99 ══")
    for alpha in (0.50, 0.85, 0.99):
        s_a = power_iter(google_matrix(Gb, alpha=alpha), [1 / 8] * 8, 100)[100]
        print(f"  alpha={alpha:.2f} -> P8={s_a[7]*100:.2f}%, P1={s_a[0]*100:.2f}%")


if __name__ == "__main__":
    main()
