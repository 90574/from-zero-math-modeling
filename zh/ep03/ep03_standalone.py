#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第 3 集 · 27 艘对 33 艘：两个互相咬死的数（纯标准库单文件版）

零第三方依赖，不依赖项目内任何文件。
复制本文件到本机运行 `python3 ep03_standalone.py`，即可复现正片全部核心数字并体验思考题。

教材来源：Giordano / Fox / Horton, A First Course in Mathematical Modeling, Section 1.4
  - Ex.1 租车宿命（奥兰多 ⇄ 坦帕）
  - Ex.2 特拉法加海战（正面硬刚 vs 纳尔逊分批吃掉 & 平方律）
  - Ex.3 猫头鹰 vs 老鹰（非线性竞争与二维刀锋）
  - Ex.4 区域机场三航司（3×3 迭代，为 Ep04 矩阵铺路）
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
    print("══ 1. 租车宿命（奥兰多 ⇄ 坦帕，共 7,000 辆）══")
    h1 = sim_rental(7000, 0, 7)
    h2 = sim_rental(0, 7000, 7)
    print(f"从 (7000, 0) 出发: 第 1 天 ({h1[1][0]:.1f}, {h1[1][1]:.1f}), 第 3 天 ({h1[3][0]:.1f}, {h1[3][1]:.1f}), 第 7 天 ({h1[7][0]:.3f}, {h1[7][1]:.3f}), 误差 {abs(h1[7][0]-3000):.3f}")
    print(f"从 (0, 7000) 出发: 第 7 天 ({h2[7][0]:.3f}, {h2[7][1]:.3f}), 误差 {abs(h2[7][0]-3000):.3f}")
    print(f"每日缩放率 r = 0.3, 0.3^7 = {0.3**7:.6f}")

    print("\n══ 2. 特拉法加海战（27 vs 33，统一 k = 0.05）══")
    fc = sim_clash(27, 33, k=0.05)
    print(f"正面硬刚: 第 {len(fc)-1} 轮英归零, 法西剩 {fc[-1][1]:.2f} 艘")
    ba, bb, bc = sim_nelson()
    print(f"纳尔逊分批 (3+17+13): A完 ({ba[0]:.2f}, {ba[1]:.2f}) -> B完 ({bb[0]:.2f}, {bb[1]:.2f}) -> C完 ({bc[0]:.4f}, {bc[1]:.4f})")
    sq_full, sq_brit, sq_split = 33**2, 27**2, 3**2 + 17**2 + 13**2
    print(f"平方律直觉: 33^2={sq_full}, 27^2={sq_brit}, sqrt(360)={math.sqrt(sq_full-sq_brit):.2f}; 拆三段={sq_split} (占比 {sq_split/sq_full:.4f})")

    print("\n══ 3. 猫头鹰 vs 老鹰（平衡点 150, 200）══")
    r_plus = sim_raptors(151, 199, 29)
    r_minus = sim_raptors(149, 201, 29)
    r_fair = sim_raptors(10, 10, 29)
    print(f"Case 1 (151, 199) 第 {len(r_plus)-1} 天: 猫头鹰 {r_plus[-1][0]:.4f}, 老鹰 {r_plus[-1][1]:.4f}")
    print(f"Case 2 (149, 201) 第 {len(r_minus)-1} 天: 猫头鹰 {r_minus[-1][0]:.4f}, 老鹰 {r_minus[-1][1]:.4f}")
    print(f"Case 3 (10, 10)   第 {len(r_fair)-1} 天: 猫头鹰 {r_fair[-1][0]:.4f}, 老鹰 {r_fair[-1][1]:.4f}")

    print("\n══ 4. 三家航司（Ep04 矩阵钩子，4,000 常旅客）══")
    s, u, a = sim_airlines(0, 0, 4000, 20)
    print(f"全投美航 (0, 0, 4000) 第 20 周: S={s:.2f}, U={u:.2f}, A={a:.2f}")

    print("\n══ 思考题 1 提示：把英军砍到 20 艘试试（可自行改分组）══")
    _, _, bc20 = sim_nelson(b_init_a=10.0, b_reserve=10.0, groups=(3.0, 17.0, 13.0))
    print(f"20 艘 (10+10) 吃 3+17+13 粗试: 英剩 {bc20[0]:.2f}, 法西残 {bc20[1]:.2f}（试着调整每仗回合数找极限！）")


if __name__ == "__main__":
    main()
