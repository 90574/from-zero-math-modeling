# 《从零开始的数学建模》配套代码

**简体中文** | [English](README.en.md)

本仓库存放系列视频《从零开始的数学建模》的配套 Jupyter Notebook 与零依赖 Python 脚本。每集按独立文件夹组织，**完全自包含**，不依赖任何外部制作工程。

## 目录

| 集数 | 标题 | Notebook（完整版） | 纯标准库脚本（零依赖） | 内容简介 |
|---|---|---|---|---|
| 第 1 集 | 培养皿里的 662 | [zh/ep01/ep01.ipynb](zh/ep01/ep01.ipynb) | [zh/ep01/ep01_standalone.py](zh/ep01/ep01_standalone.py) | 前 8 小时指数拟合外推崩溃（46,214 vs 661.8，偏 69.8 倍）、每小时增量 `Δp` 衰减、logistic 承载力模型（`K=665`，误差 `+0.4`）、对数直线 / SSE vs SAE / logit 回归与思考题 |
| 第 2 集 | 把弯弓拍直 | [zh/ep02/ep02.ipynb](zh/ep02/ep02.ipynb) | [zh/ep02/ep02_standalone.py](zh/ep02/ep02_standalone.py) | 扔掉时间轴看 `Δp` 对 `p`、两招拍直倒扣弯弓（`Δp/p` 与 `p(665−p)`）、纯加减乘数值滚雪球、地高辛稳定平衡（`|r|<1`）vs 退休年金不稳定平衡（`|r|>1`）、通项公式 / 震荡 / 逻辑斯蒂混沌进阶格与 3 道思考题 |
| 第 3 集 | 27 艘对 33 艘：两个互相咬死的数 | [zh/ep03/ep03.ipynb](zh/ep03/ep03.ipynb) | [zh/ep03/ep03_standalone.py](zh/ep03/ep03_standalone.py) | 奥兰多 ⇄ 坦帕租车稳态收敛（7 天锁死 `3000:4000`）、1805 特拉法加海战正面团灭 vs 纳尔逊分批吃掉（稳剩 `12.6` 艘）与兰彻斯特平方律、猫头鹰 vs 老鹰非线性二维刀锋、三家航司 3×3 预告与 3 道思考题 |
| 第 4 集 | 矩阵就是收纳盒：从三家航司到谷歌 PageRank | [zh/ep04/ep04.ipynb](zh/ep04/ep04.ipynb) | [zh/ep04/ep04_standalone.py](zh/ep04/ep04_standalone.py) | 三家航司按列线性组合与 `A²⁰` 稳态（100% 垄断仍跌回 `25%`）、3 页/8 页网 PageRank（同 3 票差 `3.44×`）、高斯消元 vs 稀疏迭代差 15 个数量级、删 `7→1` 蜘蛛陷阱归零与 `0.85` 随机传送门修复、`α` 参数实验 |
| 番外 01 | 拿谷歌搜索算法算穿大富翁 | [zh/sp01/sp01.ipynb](zh/sp01/sp01.ipynb) | [zh/sp01/sp01_standalone.py](zh/sp01/sp01_standalone.py) | 经典美版 40 格大富翁 123 态精确马尔可夫链（前期交 $50 出狱 vs 后期蹲满 3 轮）、20 万步蒙特卡洛交叉验证（最大偏差 `0.0695 pp`）、监狱喷泉与橙色三兄弟（`8.81%` / 3 房 `29.2` 次回本）、深蓝 vs 橙色酒店（`+$690` 仅多 `$0.05/轮`）与后期坐牢避租降幅（`-5.79%`） |
| 第 5 集 | 方程无解怎么办？最小二乘法与过拟合陷阱 | [zh/ep05/ep05.ipynb](zh/ep05/ep05.ipynb) | [zh/ep05/ep05_standalone.py](zh/ep05/ep05_standalone.py) | 3 点几何投影与正规方程（`AᵀAx=Aᵀb`）、切比雪夫 vs 最小二乘离群点劫持实验（偏移差 `4.5×`）、酵母 `18×2→2×2` 旧账回归（`K=635.7`、`R²=0.9283`）、2012 北极海冰 1/5/11 次过拟合（次年 1 月飙到 `91.15`）与留出 12 月闭卷考、三角周期基思考题 |

> 英文版见 [en/ep01/](en/ep01/)、[en/ep02/](en/ep02/)、[en/ep03/](en/ep03/) 与 [en/ep04/](en/ep04/)（说明见 [README.en.md](README.en.md)）。

## 运行方式

1. **零环境一键运行（最省事，推荐首次体验）**
   直接打开对应集目录下的 `*_standalone.py`（例如 [zh/ep01/ep01_standalone.py](zh/ep01/ep01_standalone.py)），仅使用 Python 3 标准库，无需安装任何第三方包：
   ```bash
   python3 zh/ep01/ep01_standalone.py
   python3 zh/ep02/ep02_standalone.py
   python3 zh/ep03/ep03_standalone.py
   python3 zh/ep04/ep04_standalone.py
   python3 zh/sp01/sp01_standalone.py
   python3 zh/ep05/ep05_standalone.py
   ```
   也可以直接复制全文到任意在线 Python 解释器运行。

2. **完整 Notebook 交互运行**
   - **本机运行（Jupyter / VS Code）**：
     ```bash
     git clone https://github.com/90574/from-zero-math-modeling.git
     cd from-zero-math-modeling
     pip install -r requirements.txt
     jupyter lab
     ```
     打开对应集数的 Notebook（如 `zh/ep01/ep01.ipynb`、`zh/ep02/ep02.ipynb`、`zh/ep03/ep03.ipynb`、`zh/ep04/ep04.ipynb`、`zh/sp01/sp01.ipynb`、`zh/ep05/ep05.ipynb`）即可运行全部文本、公式与图表。
   - **国内免代理在线运行**：下载对应集数的 `.ipynb` 文件，上传至 **魔搭 ModelScope Notebook**（<https://modelscope.cn>）或同步至 Gitee 后在线打开运行。

## 参考书目与延伸阅读（Reference Books）

> **版权说明**：本仓库仅提供参考书目索引与官方开源教材链接，**不托管也不分发任何商业版权 PDF**。

### 官方免费 / 开源教材（可直接通过官方链接免费阅读或下载）

| 书名 | 作者 | 领域 / 适用阶段 | 官方获取 |
|---|---|---|---|
| *Modeling and Simulation in Python* | Allen B. Downey | 离散/连续 Python 数值建模实战（全系列强烈推荐） | [在线版与 Notebook](https://allendowney.github.io/ModSimPy/) · [官方 PDF](https://greenteapress.com/modsimpy/ModSimPy3.pdf) |
| *Understanding Linear Algebra* | David Austin | 线性代数与应用建模（马尔可夫链、最小二乘、SVD、PCA、动力系统，CC-BY-4.0） | [在线版](https://understandinglinearalgebra.org/) · [官方 PDF](https://understandinglinearalgebra.org/ula.pdf) |
| *Immersive Linear Algebra* | Jacob Ström, Kalle Åström, Tomas Akenine-Möller | 线性代数几何直觉（带 2D/3D 交互图解） | [免费交互在线版](https://immersivemath.com/ila/index.html) |
| *Linear Algebra Done Right* (4th ed.) | Sheldon Axler | 线性代数严谨理论参考（Springer 开放获取） | [官方英文 PDF](https://linear.axler.net/LADR4e.pdf) · [官方中文 PDF](https://linear.axler.net/LADR4eChinese.pdf) |
| *Mathematics for Machine Learning* | Marc Peter Deisenroth, A. Aldo Faisal, Cheng Soon Ong | 线代、矩阵分解、向量微积分与数据建模衔接 | [官方免费 PDF](https://mml-book.github.io/book/mml-book.pdf) |

### 经典商业参考书（仅列书目，请通过正版渠道或图书馆查阅）

- **建模主线**：Frank R. Giordano, William P. Fox, Steven B. Horton, *A First Course in Mathematical Modeling* (5th ed., Cengage Learning) —— 本系列建模主线，第 1–3 集酵母、地高辛、退休年金、租车、特拉法加海战、猫头鹰老鹰与三航司模型数据来源。
- **线性代数（工科与计算）**：Ron Larson, David C. Falvo, *Elementary Linear Algebra* (Houghton Mifflin Harcourt / Cengage)。
- **线性代数（Python 实操）**：Makoto Tsukada 等, *Linear Algebra with Python: Theory and Applications* (Springer, 2023)。
- **线性代数（理论基础）**：Hugo J. Woerdeman, *Linear Algebra: What You Need to Know* (CRC Press, 2021)。
- **线性代数（应用与最小二乘）**：Stephen Boyd, Lieven Vandenberghe, *Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares* (Cambridge University Press)。
- **线性代数（经典教学）**：Gilbert Strang, *Introduction to Linear Algebra* (Wellesley-Cambridge Press)。
- **非线性建模与动力系统延伸**：Steven H. Strogatz, *Nonlinear Dynamics and Chaos* (CRC Press)。

## 数据出处

- **第 1 集**：R. Pearl, "The Growth of Population", *Quarterly Review of Biology* 2 (1927): 532–548，转录自 Giordano / Fox / Horton, *A First Course in Mathematical Modeling*, Fig 1.7 & 1.8。（注：承载力 `K = 665` 为教材按趋势估计的上限，实测最高为第 18 小时的 `661.8`。）
- **第 2 集**：Giordano / Fox / Horton, *A First Course in Mathematical Modeling*, Ch 1.2–1.3 (Fig 1.7–1.10, Table 1.2, Example 3/4/6, Fig 1.18–1.19)；酵母原始数据源自 R. Pearl (1927)。
- **第 3 集**：Giordano / Fox / Horton, *A First Course in Mathematical Modeling*, Section 1.4 Systems of Difference Equations (Examples 1–4, Fig 1.24–1.26, Eq. 1.10)。
- **第 4 集**：Giordano / Fox / Horton, *A First Course in Mathematical Modeling*, Ch 1.4 Example 4 (3 Airlines)；David Austin, *Understanding Linear Algebra*, Section 4.5 (Google PageRank)。
- **番外 01**：经典美版 40 格大富翁（US Classic 1935–2008 标准 16 机会卡 / 16 公益卡牌堆与地租表），基于 123 态精确马尔可夫链与 200,000 步随机模拟交叉验证。
- **第 5 集**：Giordano / Fox / Horton, *A First Course in Mathematical Modeling*, Ch 3.2 (Chebyshev vs Least Squares)；David Austin, *Understanding Linear Algebra* (CC-BY-4.0), Section 6.5.2 (Projection & Normal Equations) & Section 6.5.5 (2012 Arctic Sea Ice `sea_ice.csv`)；R. Pearl (1927) / T. Carlson (1913) 酵母观测数据。

## 许可协议

本仓库中的代码与 Notebook 内容采用 [MIT License](LICENSE) 开源。

