"""Three scatter plots of simulated returns with correlation +0.9, 0 and -0.9.

Run: uv run python shared/figures/src/correlation-scatter.py
Writes shared/figures/correlation-scatter.png. Data are simulated (seeded), for illustration only.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "correlation-scatter.png"

rng = np.random.default_rng(7)
n = 200
fig, axes = plt.subplots(1, 3, figsize=(9, 3.2), sharex=True, sharey=True)
for ax, rho in zip(axes, [0.9, 0.0, -0.9]):
    cov = [[1.0, rho], [rho, 1.0]]
    x, y = rng.multivariate_normal([0, 0], cov, size=n).T
    x, y = 5 * x, 5 * y  # returns in %, standard deviation 5%
    ax.scatter(x, y, s=8, alpha=0.6, color="#2f5d8a")
    ax.axhline(0, color="grey", lw=0.6)
    ax.axvline(0, color="grey", lw=0.6)
    ax.set_title(f"correlation = {rho:+.1f}", fontsize=10)
    ax.set_xlabel("return on asset A (%)")
axes[0].set_ylabel("return on asset B (%)")
fig.suptitle("Simulated monthly returns of two assets (illustration)", fontsize=10)
fig.tight_layout()
fig.savefig(OUT, dpi=150, facecolor="white")
print(f"wrote {OUT}")
