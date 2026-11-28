"""Draw the limiting transverse disk used in Appendix A."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np


BLUE = "#23587a"


def draw_disk(ax):
    ax.add_patch(Circle((0, 0), 1, facecolor="#e9f2f7",
                        edgecolor=BLUE, linewidth=1.5))
    for angle in np.pi * np.array([0, .26, .53, .82, 1.1, 1.36, 1.65]):
        tip = .98 * np.array([np.cos(angle), np.sin(angle)])
        ax.annotate("", xy=tip, xytext=(0, 0),
                    arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.05))
    ax.plot(0, 0, "o", ms=4, color=BLUE)
    ax.text(.23, -.15, r"$(0,\mathbf{x}_{\star})$", va="top", fontsize=10.5)
    ax.text(.52, .09, r"$r_\perp$", color=BLUE)
    ax.text(0, -1.20, r"Plane $x=x_{\star}$ at translated time $0$",
            ha="center", va="top", fontsize=10.5)
    ax.set(xlim=(-1.54, 1.54), ylim=(-1.48, 1.14), aspect="equal")
    ax.axis("off")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).resolve().parents[1]
                        / "images" / "transverse_geometry.pdf")
    args = parser.parse_args()
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                         "mathtext.fontset": "stix", "pdf.fonttype": 42})
    fig, ax = plt.subplots(figsize=(3.2, 2.45), layout="constrained")
    draw_disk(ax)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output)
    plt.close(fig)


if __name__ == "__main__":
    main()

