# Mathematical Modeling from Zero — Companion Code

[简体中文](README.md) | **English**

Companion Jupyter Notebooks and zero-dependency Python scripts for the video series *Mathematical Modeling from Zero* (*《从零开始的数学建模》*). Each episode lives in its own folder and is **100% self-contained**, with no external project dependencies.

## Episodes

| Episode | Title | Notebook (Full) | Standalone Script (Stdlib Only) | Summary |
|---|---|---|---|---|
| Episode 1 | 662 in a Petri Dish | [en/ep01/ep01.ipynb](en/ep01/ep01.ipynb) | [en/ep01/ep01_standalone.py](en/ep01/ep01_standalone.py) | Exponential fit on the first 8 hours and its 18-hour blowup (46,214 vs 661.8 — off by 69.8×), hourly growth `Δp` slowdown, logistic carrying-capacity model (`K=665`, error `+0.4`), log-linearization / SSE vs SAE / logit regression & exercises |
| Episode 2 | Straightening the Curve | [en/ep02/ep02.ipynb](en/ep02/ep02.ipynb) | [en/ep02/ep02_standalone.py](en/ep02/ep02_standalone.py) | Dropping the time axis (`Δp` vs `p`), two ways to straighten the inverted arch (`Δp/p` vs `p` and `Δp` vs `p(665−p)`), discrete iteration with only `+ − ×`, stable equilibrium in digoxin (`|r|<1`) vs unstable equilibrium in a retirement annuity (`|r|>1`), closed-form solution / oscillation / logistic chaos & 3 exercises |
| Episode 3 | 27 vs 33: Two Coupled Numbers | [en/ep03/ep03.ipynb](en/ep03/ep03.ipynb) | [en/ep03/ep03_standalone.py](en/ep03/ep03_standalone.py) | Orlando ⇄ Tampa rental-car convergence (locked to `3000:4000` in 7 days), Battle of Trafalgar head-on wipeout vs Nelson's split (`12.6` ships surviving) & Lanchester Square Law, Owls vs Hawks nonlinear 2D saddle, 3-airline 3×3 matrix preview & 3 exercises |
| Episode 4 | From 3 Airlines to Google PageRank | [en/ep04/ep04.ipynb](en/ep04/ep04.ipynb) | [en/ep04/ep04_standalone.py](en/ep04/ep04_standalone.py) | 3-airline column linear combinations & `A²⁰` steady state (100% monopoly still drops to `25%`), 3-page & 8-page Google PageRank (same 3 links, `3.44×` apart), Gaussian elimination vs sparse iteration (15 orders of magnitude), cutting `7→1` spider trap & `0.85` teleport fix, `α` knob experiment |

> Chinese versions are in [zh/ep01/](zh/ep01/), [zh/ep02/](zh/ep02/), [zh/ep03/](zh/ep03/), and [zh/ep04/](zh/ep04/) (see [README.md](README.md)).

## How to Run

1. **Zero-setup standalone script (fastest way to try)**
   Open any `*_standalone.py` file (e.g., [en/ep01/ep01_standalone.py](en/ep01/ep01_standalone.py) or [en/ep02/ep02_standalone.py](en/ep02/ep02_standalone.py)). It uses only the Python 3 standard library — no packages required:
   ```bash
   python3 en/ep01/ep01_standalone.py
   python3 en/ep02/ep02_standalone.py
   python3 en/ep03/ep03_standalone.py
   python3 en/ep04/ep04_standalone.py
   ```
   You can also copy and paste the file into any online Python interpreter.

2. **Full interactive Notebook**
   - **Local (Jupyter Lab / VS Code)**:
     ```bash
     git clone https://github.com/90574/from-zero-math-modeling.git
     cd from-zero-math-modeling
     pip install -r requirements.txt
     jupyter lab
     ```
     Open `en/ep01/ep01.ipynb`, `en/ep02/ep02.ipynb`, `en/ep03/ep03.ipynb`, or `en/ep04/ep04.ipynb` to run all explanations, equations, and plots.
   - **Online (China mainland, no proxy needed)**: Download any `.ipynb` file and upload it to **ModelScope Notebook** (<https://modelscope.cn>) or mirror to Gitee.

## Reference Books & Further Reading

> **Copyright Notice**: This repository only provides a bibliography and links to official open-access textbooks. **No commercial copyrighted PDFs are hosted or distributed here.**

### Official Free / Open-Access Textbooks

| Title | Author(s) | Topic / Stage | Official Access |
|---|---|---|---|
| *Modeling and Simulation in Python* | Allen B. Downey | Discrete & continuous numerical modeling in Python (strongly recommended) | [Online Book & Notebooks](https://allendowney.github.io/ModSimPy/) · [Official PDF](https://greenteapress.com/modsimpy/ModSimPy3.pdf) |
| *Understanding Linear Algebra* | David Austin | Linear algebra & applied modeling (Markov chains, least squares, SVD, PCA, dynamical systems, CC-BY-4.0) | [Online Book](https://understandinglinearalgebra.org/) · [Official PDF](https://understandinglinearalgebra.org/ula.pdf) |
| *Immersive Linear Algebra* | Jacob Ström, Kalle Åström, Tomas Akenine-Möller | Geometric intuition for linear algebra with interactive 2D/3D figures | [Free Interactive Edition](https://immersivemath.com/ila/index.html) |
| *Linear Algebra Done Right* (4th ed.) | Sheldon Axler | Rigorous linear algebra reference (Springer Open Access) | [Official English PDF](https://linear.axler.net/LADR4e.pdf) · [Official Chinese PDF](https://linear.axler.net/LADR4eChinese.pdf) |
| *Mathematics for Machine Learning* | Marc Peter Deisenroth, A. Aldo Faisal, Cheng Soon Ong | Linear algebra, matrix decompositions, vector calculus & data modeling | [Official Free PDF](https://mml-book.github.io/book/mml-book.pdf) |

### Classic Commercial Textbooks (Bibliography Only — Please Obtain via Official Channels or Libraries)

- **Core Modeling Spine**: Frank R. Giordano, William P. Fox, Steven B. Horton, *A First Course in Mathematical Modeling* (5th ed., Cengage Learning) — primary modeling spine and source of the yeast, digoxin, retirement annuity, rental cars, Trafalgar, owls vs hawks, and regional airlines models in Episodes 1–3.
- **Linear Algebra (Engineering & Computation)**: Ron Larson, David C. Falvo, *Elementary Linear Algebra* (Houghton Mifflin Harcourt / Cengage).
- **Linear Algebra (Python Practice)**: Makoto Tsukada et al., *Linear Algebra with Python: Theory and Applications* (Springer, 2023).
- **Linear Algebra (Theory)**: Hugo J. Woerdeman, *Linear Algebra: What You Need to Know* (CRC Press, 2021).
- **Linear Algebra (Applied & Least Squares)**: Stephen Boyd, Lieven Vandenberghe, *Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares* (Cambridge University Press).
- **Linear Algebra (Classic)**: Gilbert Strang, *Introduction to Linear Algebra* (Wellesley-Cambridge Press).
- **Nonlinear Dynamics & Chaos**: Steven H. Strogatz, *Nonlinear Dynamics and Chaos* (CRC Press).

## Data Sources

- **Episode 1**: R. Pearl, "The Growth of Population", *Quarterly Review of Biology* 2 (1927): 532–548, transcribed from Giordano / Fox / Horton, *A First Course in Mathematical Modeling*, Fig 1.7 & 1.8. (Note: carrying capacity `K = 665` is the textbook's trend-estimated ceiling; the highest observed value is `661.8` at hour 18.)
- **Episode 2**: Giordano / Fox / Horton, *A First Course in Mathematical Modeling*, Ch 1.2–1.3 (Fig 1.7–1.10, Table 1.2, Examples 3/4/6, Fig 1.18–1.19); original yeast data from R. Pearl (1927).
- **Episode 3**: Giordano / Fox / Horton, *A First Course in Mathematical Modeling*, Section 1.4 Systems of Difference Equations (Examples 1–4, Fig 1.24–1.26, Eq. 1.10).
- **Episode 4**: Giordano / Fox / Horton, *A First Course in Mathematical Modeling*, Ch 1.4 Example 4 (3 Airlines); David Austin, *Understanding Linear Algebra*, Section 4.5 (Google PageRank).

## License

All code and Notebook content in this repository is released under the [MIT License](LICENSE).
