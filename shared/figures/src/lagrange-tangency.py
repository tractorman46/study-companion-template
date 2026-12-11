"""Minimising two-asset portfolio variance subject to w1 + w2 = 1: level curves and the constraint.

Run: uv run python shared/figures/src/lagrange-tangency.py
Writes shared/figures/lagrange-tangency.png.
Fictional assets: standard deviations 0.20 and 0.30, correlation 0.2, so covariance 0.012.
The objective is (1/2) * portfolio variance, as on Advanced Investments lecture 1 slide 25.
The constrained minimum is w1 = (0.09 - 0.012) / (0.04 + 0.09 - 0.024) = 0.736.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "lagrange-tangency.png"

v1, v2, c = 0.04, 0.09, 0.012


def half_var(w1, w2):
    return 0.5 * (w1**2 * v1 + w2**2 * v2 + 2 * w1 * w2 * c)


g = np.linspace(-0.2, 1.4, 300)
W1, W2 = np.meshgrid(g, g)
Z = half_var(W1, W2)

w1s = (v2 - c) / (v1 + v2 - 2 * c)
w2s = 1 - w1s
zs = half_var(w1s, w2s)

fig, ax = plt.subplots(figsize=(5.6, 4.8))
cs = ax.contour(W1, W2, Z, levels=[zs * k for k in (0.25, 0.6, 1.0, 1.6, 2.4)], colors="#2f5d8a", linewidths=1)
ax.clabel(cs, fmt="%.4f", fontsize=7)
ax.plot(g, 1 - g, color="#b3261e", lw=2, label="constraint: w1 + w2 = 1")
ax.plot(w1s, w2s, "o", color="black", ms=6)
ax.annotate(f"minimum on the line:\nw1 = {w1s:.3f}, w2 = {w2s:.3f}", (w1s, w2s), xytext=(0.82, 0.55), fontsize=8,
            arrowprops=dict(arrowstyle="-", lw=0.8))
ax.plot(0, 0, "x", color="grey")
ax.annotate("unconstrained minimum\n(invest nothing)", (0, 0), xytext=(0.05, -0.15), fontsize=8, color="grey")
ax.set_xlim(-0.2, 1.4)
ax.set_ylim(-0.2, 1.4)
ax.set_aspect("equal")
ax.set_xlabel("w1 (weight in asset 1)")
ax.set_ylabel("w2 (weight in asset 2)")
ax.set_title("Level curves of ½·variance touch the constraint line", fontsize=10)
ax.legend(fontsize=8, loc="upper right")
fig.tight_layout()
fig.savefig(OUT, dpi=150, facecolor="white")
print(f"wrote {OUT}")
