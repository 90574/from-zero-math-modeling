#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《从零开始的数学建模》番外 Sp01：用转移矩阵算穿大富翁 — 零依赖单文件版
仅用 Python 3 标准库，直接运行即可复现视频中的全部数字 + 20 万步蒙特卡洛校验。
"""
import random

SQUARES = [
    (0, "起点 GO"), (1, "地中海大道"), (2, "公益基金 1"), (3, "波罗的海大道"), (4, "所得税"),
    (5, "雷丁铁路"), (6, "东方大道"), (7, "机会 1"), (8, "佛蒙特大道"), (9, "康涅狄格大道"),
    (10, "监狱 / 探监"), (11, "圣查尔斯广场"), (12, "电力公司"), (13, "州立大道"), (14, "弗吉尼亚大道"),
    (15, "宾州铁路"), (16, "圣詹姆斯广场"), (17, "公益基金 2"), (18, "田纳西大道"), (19, "纽约大道"),
    (20, "免费停车"), (21, "肯塔基大道"), (22, "机会 2"), (23, "印第安纳大道"), (24, "伊利诺伊大道"),
    (25, "B&O 铁路"), (26, "大西洋大道"), (27, "文特诺大道"), (28, "自来水厂"), (29, "马文花园"),
    (30, "直接进监狱"), (31, "太平洋大道"), (32, "北卡罗来纳大道"), (33, "公益基金 3"), (34, "宾夕法尼亚大道"),
    (35, "短线铁路"), (36, "机会 3"), (37, "公园广场"), (38, "奢侈税"), (39, "木板路"),
]
PROPS = {
    1:  ("棕色", 60,  50, [2,   4,  10,  30,   90,  160,  250]),
    3:  ("棕色", 60,  50, [4,   8,  20,  60,  180,  320,  450]),
    6:  ("浅蓝", 100, 50, [6,  12,  30,  90,  270,  400,  550]),
    8:  ("浅蓝", 100, 50, [6,  12,  30,  90,  270,  400,  550]),
    9:  ("浅蓝", 120, 50, [8,  16,  40, 100,  300,  450,  600]),
    11: ("粉红", 140, 100,[10, 20,  50, 150,  450,  625,  750]),
    13: ("粉红", 140, 100,[10, 20,  50, 150,  450,  625,  750]),
    14: ("粉红", 160, 100,[12, 24,  60, 180,  500,  700,  900]),
    16: ("橙色", 180, 100,[14, 28,  70, 200,  550,  750,  950]),
    18: ("橙色", 180, 100,[14, 28,  70, 200,  550,  750,  950]),
    19: ("橙色", 200, 100,[16, 32,  80, 220,  600,  800, 1000]),
    21: ("红色", 220, 150,[18, 36,  90, 250,  700,  875, 1050]),
    23: ("红色", 220, 150,[18, 36,  90, 250,  700,  875, 1050]),
    24: ("红色", 240, 150,[20, 40, 100, 300,  750,  925, 1100]),
    26: ("黄色", 260, 150,[22, 44, 110, 330,  800,  975, 1150]),
    27: ("黄色", 260, 150,[22, 44, 110, 330,  800,  975, 1150]),
    29: ("黄色", 280, 150,[24, 48, 120, 360,  850, 1025, 1200]),
    31: ("绿色", 300, 200,[26, 52, 130, 390,  900, 1100, 1275]),
    32: ("绿色", 300, 200,[26, 52, 130, 390,  900, 1100, 1275]),
    34: ("绿色", 320, 200,[28, 56, 150, 450, 1000, 1200, 1400]),
    37: ("深蓝", 350, 200,[35, 70, 175, 500, 1100, 1300, 1500]),
    39: ("深蓝", 400, 200,[50,100, 200, 600, 1400, 1700, 2000]),
}
GROUPS = [
    ("棕色", [1, 3]), ("浅蓝", [6, 8, 9]), ("粉红", [11, 13, 14]), ("橙色", [16, 18, 19]),
    ("红色", [21, 23, 24]), ("黄色", [26, 27, 29]), ("绿色", [31, 32, 34]), ("深蓝", [37, 39]),
]
CHANCE, CC = {7, 22, 36}, {2, 17, 33}


def nearest_rr(sq):
    return 5 if (sq < 5 or sq >= 35) else (15 if sq < 15 else (25 if sq < 25 else 35))


def nearest_util(sq):
    return 28 if 12 <= sq < 28 else 12


def resolve_landing(sq):
    if sq == 30:
        return [(10, True, 1.0)]
    if sq in CC:
        return [(0, False, 1 / 16), (10, True, 1 / 16), (sq, False, 14 / 16)]
    if sq in CHANCE:
        out = [
            (0, False, 1 / 16), (24, False, 1 / 16), (11, False, 1 / 16),
            (nearest_util(sq), False, 1 / 16), (nearest_rr(sq), False, 2 / 16),
            (5, False, 1 / 16), (39, False, 1 / 16), (10, True, 1 / 16), (sq, False, 6 / 16),
        ]
        back = (sq - 3) % 40
        if back in CC:
            for d, j, p in resolve_landing(back):
                out.append((d, j, p / 16))
        else:
            out.append((back, False, 1 / 16))
        return out
    return [(sq, False, 1.0)]


def solve_monopoly(strategy="short"):
    N = 123
    A = [[0.0] * N for _ in range(N)]
    for sq in range(40):
        for d in range(3):
            u = sq * 3 + d
            for a in range(1, 7):
                for b in range(1, 7):
                    if a == b and d == 2:
                        A[120][u] += 1 / 36
                    else:
                        nd = (d + 1) if a == b else 0
                        for dst, sj, pc in resolve_landing((sq + a + b) % 40):
                            A[120 if sj else dst * 3 + nd][u] += pc / 36
    if strategy == "short":
        for uj in (120, 121, 122):
            for a in range(1, 7):
                for b in range(1, 7):
                    nd = 1 if a == b else 0
                    for dst, sj, pc in resolve_landing((10 + a + b) % 40):
                        A[120 if sj else dst * 3 + nd][uj] += pc / 36
    else:
        for ji, nj in [(120, 121), (121, 122)]:
            for a in range(1, 7):
                for b in range(1, 7):
                    if a == b:
                        for dst, sj, pc in resolve_landing((10 + a + b) % 40):
                            A[120 if sj else dst * 3][ji] += pc / 36
                    else:
                        A[nj][ji] += 1 / 36
        for a in range(1, 7):
            for b in range(1, 7):
                for dst, sj, pc in resolve_landing((10 + a + b) % 40):
                    A[120 if sj else dst * 3][122] += pc / 36
    x = [1.0] + [0.0] * (N - 1)
    for _ in range(400):
        nx = [sum(A[i][j] * x[j] for j in range(N)) for i in range(N)]
        if max(abs(nx[i] - x[i]) for i in range(N)) < 1e-13:
            x = nx
            break
        x = nx
    sq_p = [sum(x[sq * 3 + d] for d in range(3)) for sq in range(40)]
    jv, ji = sq_p[10], x[120] + x[121] + x[122]
    sq_p[10] += ji
    return sq_p, jv, ji


def monte_carlo_short(n_rolls=200000, seed=42):
    rng = random.Random(seed)
    cnt = [0] * 40
    sq, d, in_jail = 0, 0, False
    for _ in range(n_rolls):
        a, b = rng.randint(1, 6), rng.randint(1, 6)
        if in_jail:
            in_jail, sq, d = False, 10, 0
        if a == b and d == 2:
            sq, d, in_jail = 10, 0, True
        else:
            d = (d + 1) if a == b else 0
            r, acc = rng.random(), 0.0
            for dst, sj, pc in resolve_landing((sq + a + b) % 40):
                acc += pc
                if r <= acc:
                    sq, in_jail = dst, sj
                    if sj:
                        d = 0
                    break
        cnt[sq] += 1
    return [c / n_rolls for c in cnt]


def main():
    ps, jvs, jis = solve_monopoly("short")
    pl, jvl, jil = solve_monopoly("long")
    print("=== 1. 单格踩点率核心真值（前期立刻交 $50 出狱） ===")
    print(f"10号监狱: {ps[10]*100:.2f}% (探监 {jvs*100:.2f}% + 狱中 {jis*100:.2f}%, {ps[10]/0.025:.2f}x)")
    print(f"24号伊利诺伊: {ps[24]*100:.2f}%, 0号GO: {ps[0]*100:.2f}%, 19号纽约: {ps[19]*100:.2f}%, 25号B&O铁路: {ps[25]*100:.2f}%")
    print(f"37号公园广场: {ps[37]*100:.2f}%, 39号木板路: {ps[39]*100:.2f}%, 30号直接进监狱: {ps[30]*100:.2f}%")

    print("\n=== 2. 色组回本账本（3房 / 酒店） ===")
    for name, idxs in GROUPS:
        tp = sum(ps[i] for i in idxs)
        buy = sum(PROPS[i][1] for i in idxs)
        hc = PROPS[idxs[0]][2]
        c3, c5 = buy + 3 * len(idxs) * hc, buy + 5 * len(idxs) * hc
        e3 = sum(ps[i] * PROPS[i][3][4] for i in idxs)
        e5 = sum(ps[i] * PROPS[i][3][6] for i in idxs)
        print(f"{name}: 踩点 {tp*100:.2f}% | 3房 ${c3} E=${e3:.2f} 回本 {c3/e3:.1f} 次 | 酒店 ${c5} E=${e5:.2f} 回本 {c5/e5:.1f} 次")

    print("\n=== 3. 橙色 0房->酒店 边际甜点 ===")
    for lv, lbl in [(1, "0房"), (2, "1房"), (3, "2房"), (4, "3房"), (5, "4房"), (6, "酒店")]:
        c = 560 + (lv - 1) * 300
        e = sum(ps[i] * PROPS[i][3][lv] for i in [16, 18, 19])
        print(f"橙色{lbl}: 投入 ${c} 期望 ${e:.2f} 回本 {c/e:.1f} 次")

    print("\n=== 4. 后期蹲满3轮策略反转 ===")
    r3_s = sum(ps[i] * PROPS[i][3][4] for i in PROPS)
    r3_l = sum(pl[i] * PROPS[i][3][4] for i in PROPS)
    print(f"蹲狱10号格: {pl[10]*100:.2f}% (狱中 {jil*100:.2f}%, {pl[10]/0.025:.2f}x)")
    print(f"全盘3房挨宰租金: ${r3_s:.2f} -> ${r3_l:.2f} (直降 {(1 - r3_l/r3_s)*100:.2f}%)")

    mc = monte_carlo_short(200000, seed=42)
    diff_pp = max(abs(mc[i] - ps[i]) * 100 for i in range(40))
    print(f"\n=== 5. 20万步蒙特卡洛交叉验证 ===\n最大单格误差: {diff_pp:.4f} 个百分点")


if __name__ == "__main__":
    main()
