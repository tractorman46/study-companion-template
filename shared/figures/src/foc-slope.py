"""A hump-shaped function with three tangent lines: positive, zero and negative slope.

Run: uv run python shared/figures/src/foc-slope.py
Writes shared/figures/foc-slope.png. f(x) = 10x - x^2 (illustration only), maximum at x = 5.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "foc-slope.png"

x = np.linspace(0, 10, 300)
f = 10 * x - x**2

fig, ax = plt.subplots(figsize=(6.5, 3.6))
ax.plot(x, f, color="#2f5d8a", lw=2.4, label="f(x) = 10x − x²")
for x0, col, dx, dy in [(2, "#3d8a6b", -2.2, 1.0), (5, "#b3261e", -0.5, 2.0), (8, "#b07a2a", 0.5, 1.0)]:
    slope = 10 - 2 * x0
    xs = np.linspace(x0 - 1.6, x0 + 1.6, 10)
    ax.plot(xs, 10 * x0 - x0**2 + slope * (xs - x0), color=col, lw=1.4)
    ax.plot(x0, 10 * x0 - x0**2, "o", color=col, ms=5)
    label = "slope 0" if slope == 0 else f"slope {slope:+d}"
    ax.annotate(label, (x0, 10 * x0 - x0**2), xytext=(x0 + dx, 10 * x0 - x0**2 + dy),
                fontsize=9, color=col)
ax.set_ylim(0, 30)
ax.set_xlabel("x (the choice)")
ax.set_ylabel("f(x) (the objective)")
ax.set_title("At the top the slope is zero: f′(x) = 10 − 2x = 0 gives x = 5", fontsize=10)
ax.legend(fontsize=9, loc="lower center")
fig.tight_layout()
fig.savefig(OUT, dpi=150, facecolor="white")
print(f"wrote {OUT}")
