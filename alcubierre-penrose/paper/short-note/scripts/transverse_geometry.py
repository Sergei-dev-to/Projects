"""Draw the transverse disk and the front rim used in Appendices A and C."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np


BLUE = "#23587a"
GREEN = "#235f4b"
RUST = "#9b372e"
GRAY = "#5b6368"


def draw_disk(ax):
    ax.set_title("(a) Limiting transverse disk", loc="left")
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


def draw_rim(ax):
    ax.set_title("(b) Sideways geodesic from the front rim", loc="left")
    cap_radius = .55
    y = np.linspace(0, .995, 240)
    psi = np.zeros_like(y)
    beyond_cap = y > cap_radius
    psi[beyond_cap] = np.exp(1 / (1 - cap_radius**2)
                            - 1 / (y[beyond_cap]**2 - cap_radius**2))
    wall_x = np.sqrt(1 - psi)
    ax.fill_betweenx(y, 0, wall_x, color="#eaf2ee")
    ax.plot(wall_x, y, color=GREEN, lw=1.6)
    ax.plot([1, 1], [0, cap_radius], color=GREEN, lw=2.8)
    ax.plot([1, 1], [cap_radius, 1.05], color=GRAY, lw=1, ls=":")
    ax.annotate("", xy=(1, .91), xytext=(1, cap_radius),
                arrowprops=dict(arrowstyle="->", color=RUST, lw=1.6))
    ax.plot(1, cap_radius, "o", ms=4.5, color=RUST)
    ax.annotate(r"Rim $(1,a)$", xy=(1, cap_radius), xytext=(1.14, .48),
                va="center", arrowprops=dict(arrowstyle="-", color=GRAY, lw=.8))
    ax.text(1.07, .91, r"$(1,a+\eta)$", va="center", color=RUST)
    ax.text(1.10, .74, r"$v<-1$", va="center", color=RUST)
    ax.text(.67, .23, "Flat cap", color=GREEN)
    ax.annotate("", xy=(1.60, 0), xytext=(0, 0),
                arrowprops=dict(arrowstyle="->", color=GRAY, lw=.8))
    ax.annotate("", xy=(0, 1.05), xytext=(0, 0),
                arrowprops=dict(arrowstyle="->", color=GRAY, lw=.8))
    ax.text(1.63, 0, r"$x$", va="center")
    ax.text(0, 1.07, r"$y$", ha="center", va="bottom")
    ax.set(xlim=(-.04, 1.73), ylim=(-.20, 1.14))
    ax.axis("off")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).resolve().parents[1]
                        / "images" / "transverse_geometry.pdf")
    args = parser.parse_args()
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                         "mathtext.fontset": "stix", "pdf.fonttype": 42})
    fig, axes = plt.subplots(1, 2, figsize=(6.4, 2.35), layout="constrained")
    draw_disk(axes[0])
    draw_rim(axes[1])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output)
    plt.close(fig)


if __name__ == "__main__":
    main()

