#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《从零开始的数学建模》第 5 集 · 方程无解怎么办？最小二乘法与过拟合陷阱
零依赖单文件版（仅用 Python 3 标准库，复制即可在本机或任意在线 Python 解释器运行）

包含 4 个完整实验：
  1. 3 点几何投影与正规方程 A^T A x = A^T b（对比「误差和=0」摆烂横线与反斜线）
  2. 切比雪夫准则 vs 最小二乘（9 个点混进 1 颗手抖离群点 (5, 11)）
  3. 收前两集酵母旧账（18×2 压成 2×2，核对截距、斜率、承载力与 R^2）
  4. 2012 北极海冰 12 个月数据：1 次欠拟合 vs 5 次合适 vs 11 次过拟合 + 留出 12 月闭卷考
  5. 思考题互动区：改离群点高度 + 把三角函数塞进矩阵 A 治好海冰乱飞
"""
from fractions import Fraction
import math


# ── 纯标准库线性代数引擎（零第三方依赖）──────────────────────────────────────
def mat_t(M):
    return [[M[r][c] for r in range(len(M))] for c in range(len(M[0]))]


def mat_mul(A, B):
    m, k_len, n = len(A), len(B), len(B[0])
    return [[sum(A[i][k] * B[k][j] for k in range(k_len)) for j in range(n)] for i in range(m)]


def mat_vec(A, x):
    return [sum(A[i][j] * x[j] for j in range(len(x))) for i in range(len(A))]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def solve_linear(M, rhs):
    """高斯消元（列主元），支持 Fraction 与 float。"""
    n = len(M)
    A = [list(row) + [rhs[i]] for i, row in enumerate(M)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(A[r][col]))
        A[col], A[piv] = A[piv], A[col]
        diag = A[col][col]
        for j in range(col, n + 1):
            A[col][j] = A[col][j] / diag
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                for j in range(col, n + 1):
                    A[r][j] = A[r][j] - f * A[col][j]
    return [A[i][n] for i in range(n)]


def ols_solve(A, b):
    """正规方程求解：A^T A x = A^T b。"""
    At = mat_t(A)
    AtA = mat_mul(At, A)
    Atb = mat_vec(At, b)
    x_hat = solve_linear(AtA, Atb)
    return AtA, Atb, x_hat


def eval_poly(coeffs, u):
    return sum(c * (u ** k) for k, c in enumerate(coeffs))


def r2_and_rmse(y_true, y_pred):
    n = len(y_true)
    mean_y = sum(y_true) / n
    sse = sum((y - yh) ** 2 for y, yh in zip(y_true, y_pred))
    sst = sum((y - mean_y) ** 2 for y in y_true)
    return 1.0 - sse / sst, math.sqrt(sse / n), sse


# ── 实验 1：3 个点 (1,1), (2,1), (3,3) —— 为什么不能只看误差和，以及几何投影 ──
print("=== 实验 1：3 点正规方程与几何投影 ===")
pts3 = [(1, 1), (2, 1), (3, 3)]
A3 = [[Fraction(1), Fraction(x)] for x, _ in pts3]
b3 = [Fraction(y) for _, y in pts3]
AtA3, Atb3, x3 = ols_solve(A3, b3)
b3_hat = mat_vec(A3, x3)
e3 = [b3[i] - b3_hat[i] for i in range(3)]
sse3 = sum(v * v for v in e3)

print(f"A^T A = {[[int(v) for v in row] for row in AtA3]}, A^T b = {[int(v) for v in Atb3]}")
print(f"正规方程解: y = {x3[0]} + {x3[1]}x | 影子 b_hat = {[str(v) for v in b3_hat]} | 误差 e = {[str(v) for v in e3]}")
print(f"正交验算: col1·e = {float(dot([r[0] for r in A3], e3)):.1f}, col2·e = {float(dot([r[1] for r in A3], e3)):.1f}")

horiz_e = [Fraction(y) - Fraction(5, 3) for _, y in pts3]
back_e = [Fraction(y) - (Fraction(11, 3) - Fraction(x)) for x, y in pts3]
sse_horiz = sum(v * v for v in horiz_e)
sse_back = sum(v * v for v in back_e)
print(
    f"SSE 对比: 最小二乘={float(sse3):.2f} ({sse3}) | 摆烂横线={float(sse_horiz):.2f} ({float(sse_horiz/sse3):.0f}x) "
    f"| 反着走斜线={float(sse_back):.2f} ({float(sse_back/sse3):.0f}x)"
)


# ── 实验 2：切比雪夫准则 vs 最小二乘（9 个点 + 1 颗手抖离群点）────────────────
def run_outlier_experiment(outlier_y=11.0):
    xs = list(range(1, 10))
    ys = [float(x) for x in xs]
    ys[4] = float(outlier_y)  # 第 5 个点 (5, 5) 手抖写成 (5, outlier_y)
    jump = outlier_y - 5.0
    # 对称分布在 x=5 处单点跳变时，切比雪夫 minimax 最优直线必为 y = x + jump/2
    cheb_shift = jump / 2.0
    A_out = [[1.0, float(x)] for x in xs]
    _, _, (ols_c, ols_m) = ols_solve(A_out, ys)
    return cheb_shift, ols_c, ols_m, cheb_shift / ols_c


print("\n=== 实验 2：离群点对决（切比雪夫 vs 最小二乘）===")
cheb_s, ols_c, ols_m, ratio = run_outlier_experiment(outlier_y=11.0)
print(f"手抖点 (5, 11): 切比雪夫 y = x + {cheb_s:.2f} | 最小二乘 y = {ols_m:.2f}x + {ols_c:.4f} | 偏移差距 {ratio:.1f}x")


# ── 实验 3：收酵母旧账（19 个时刻点 → 18×2 矩阵压成 2×2 方阵）────────────────
print("\n=== 实验 3：收前两集酵母旧账（18×2 -> 2×2）===")
YEAST_P = [
    9.6, 18.3, 29.0, 47.2, 71.1, 119.1, 174.6, 257.3, 350.7, 441.0,
    513.3, 559.7, 594.8, 629.4, 640.8, 651.1, 655.9, 659.6, 661.8,
]
p_x = YEAST_P[:-1]
rel_y = [(YEAST_P[i + 1] - YEAST_P[i]) / YEAST_P[i] for i in range(18)]
A_y = [[1.0, p] for p in p_x]
AtA_y, Atb_y, (c_y, m_y) = ols_solve(A_y, rel_y)
zero_p = -c_y / m_y
r2_y, rmse_y, _ = r2_and_rmse(rel_y, [c_y + m_y * p for p in p_x])
print(f"2×2 方阵 AtA = [[{AtA_y[0][0]:.0f}, {AtA_y[0][1]:.1f}], [{AtA_y[1][0]:.1f}, {AtA_y[1][1]:.2f}]]")
print(f"右边 Atb = [{Atb_y[0]:.4f}, {Atb_y[1]:.2f}]")
print(f"酵母回归解: 截距={c_y:.4f}, 斜率={m_y:.6f}, 承载力={zero_p:.1f}, R2={r2_y:.4f}")


# ── 实验 4：2012 北极海冰 12 个月数据 —— 多项式回归与过拟合崩盘 ──────────────
print("\n=== 实验 4：2012 北极海冰（1 次欠拟合 vs 5 次合适 vs 11 次过拟合）===")
MONTHS = list(range(1, 13))
ICE = [13.73, 14.55, 15.20, 14.63, 13.01, 10.67, 7.67, 4.72, 3.57, 5.89, 9.39, 12.01]


def fit_poly_months(months, values, deg):
    # 中心缩放 u = (m - 6.5) / 5.5 改善高次范德蒙德矩阵条件数
    A = [[((m - 6.5) / 5.5) ** k for k in range(deg + 1)] for m in months]
    _, _, coeffs = ols_solve(A, values)
    return coeffs


for deg in (1, 5, 11):
    coeffs = fit_poly_months(MONTHS, ICE, deg)
    preds = [eval_poly(coeffs, (m - 6.5) / 5.5) for m in MONTHS]
    r2, rmse, _ = r2_and_rmse(ICE, preds)
    p0 = eval_poly(coeffs, (0.0 - 6.5) / 5.5)
    p65 = eval_poly(coeffs, (6.5 - 6.5) / 5.5)
    p115 = eval_poly(coeffs, (11.5 - 6.5) / 5.5)
    p125 = eval_poly(coeffs, (12.5 - 6.5) / 5.5)
    p13 = eval_poly(coeffs, (13.0 - 6.5) / 5.5)
    print(
        f"deg={deg:>2}: R2={r2:.4f}, RMSE={rmse:.2f} | "
        f"m=0.0:{p0:6.2f}, m=6.5:{p65:5.2f}, m=11.5:{p115:5.2f}, m=12.5:{p125:5.2f}, m=13.0:{p13:6.2f}"
    )

# 闭卷考：藏起 12 月真值 (12.01)，只用 1~11 月拟合
c5_h = fit_poly_months(MONTHS[:-1], ICE[:-1], 5)
c10_h = fit_poly_months(MONTHS[:-1], ICE[:-1], 10)
pred5_dec = eval_poly(c5_h, (12.0 - 6.5) / 5.5)
pred10_dec = eval_poly(c10_h, (12.0 - 6.5) / 5.5)
print(f"闭卷考留出12月(真值12.01): 5次预测={pred5_dec:.2f}, 10次预测={pred10_dec:.2f}")


# ── 实验 5：评论区思考题动手区 ────────────────────────────────────────────────
print("\n=== 实验 5：思考题提示（可自行改参数再跑）===")
# 思考题 1 剧透验证：用周期基函数 [1, cos(2πm/12), sin(2πm/12), cos(4πm/12), sin(4πm/12)] 替代高次幂
def trig_features(m):
    w = 2.0 * math.pi * m / 12.0
    return [1.0, math.cos(w), math.sin(w), math.cos(2 * w), math.sin(2 * w)]


A_trig = [trig_features(m) for m in MONTHS]
_, _, c_trig = ols_solve(A_trig, ICE)
r2_trig, rmse_trig, _ = r2_and_rmse(ICE, [dot(c_trig, trig_features(m)) for m in MONTHS])
print(
    f"思考题1参考（5参数三角基）: R2={r2_trig:.4f}, RMSE={rmse_trig:.2f}, "
    f"次年1月(m=13)={dot(c_trig, trig_features(13.0)):.2f}（自动与1月13.73无缝循环！）"
)

# 思考题 2：把 (5, 11) 改成 (5, 25) 或 (5, 105) 看看谁先绷不住
for extreme_y in (11.0, 25.0, 105.0):
    cs, oc, _, _ = run_outlier_experiment(outlier_y=extreme_y)
    print(f"思考题2（手抖点 5 -> {extreme_y:5.1f}）: 切比雪夫偏移 +{cs:5.2f} | 最小二乘偏移 +{oc:5.2f}")
