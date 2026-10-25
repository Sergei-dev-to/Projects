"""Spatial wormhole identification and observer-side measuring worldtube."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Ellipse, FancyArrowPatch, PathPatch, Polygon, Rectangle
from matplotlib.path import Path as MplPath


BLUE = "#245f96"
GREEN = "#3f7f55"
GRAY = "#687078"
LIGHT_GRAY = "#aeb4b9"
SHEET = "#f3f4f4"
THROAT = "#e2e5e7"


def arrow(ax, start, end, color=GRAY, scale=10, lw=1.2, style="->", zorder=3):
    patch = FancyArrowPatch(
        start,
        end,
        arrowstyle=style,
        mutation_scale=scale,
        color=color,
        linewidth=lw,
        zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def mouth(ax, center, width=0.82, height=0.25):
    patch = Ellipse(
        center,
        width,
        height,
        facecolor=THROAT,
        edgecolor=GRAY,
        linewidth=1.5,
        zorder=5,
    )
    ax.add_patch(patch)


def draw_spatial_panel(ax):
    """Krasnikov-style meridional section of the two-ended spatial slice."""
    cx = 2.72
    y_low, y_high = 1.05, 3.25

    # The neck is drawn behind the two exterior sheets.
    verts = [
        (cx - 0.40, y_high),
        (cx - 0.62, 2.78),
        (cx - 0.62, 1.52),
        (cx - 0.40, y_low),
        (cx + 0.40, y_low),
        (cx + 0.62, 1.52),
        (cx + 0.62, 2.78),
        (cx + 0.40, y_high),
        (cx - 0.40, y_high),
    ]
    codes = [
        MplPath.MOVETO,
        MplPath.CURVE4,
        MplPath.CURVE4,
        MplPath.CURVE4,
        MplPath.LINETO,
        MplPath.CURVE4,
        MplPath.CURVE4,
        MplPath.CURVE4,
        MplPath.CLOSEPOLY,
    ]
    ax.add_patch(
        PathPatch(
            MplPath(verts, codes),
            facecolor=THROAT,
            edgecolor=GRAY,
            linewidth=1.5,
            zorder=1,
        )
    )

    upper = Polygon(
        [(0.40, 3.02), (4.75, 3.02), (5.12, 3.49), (0.77, 3.49)],
        closed=True,
        facecolor=SHEET,
        edgecolor=LIGHT_GRAY,
        linewidth=1.2,
        zorder=2,
    )
    lower = Polygon(
        [(0.40, 0.82), (4.75, 0.82), (5.12, 1.29), (0.77, 1.29)],
        closed=True,
        facecolor=SHEET,
        edgecolor=LIGHT_GRAY,
        linewidth=1.2,
        zorder=2,
    )
    ax.add_patch(upper)
    ax.add_patch(lower)
    mouth(ax, (cx, y_high))
    mouth(ax, (cx, y_low))

    # Observer-side measuring sphere in the meridional section.
    ax.add_patch(
        Ellipse(
            (cx, y_low),
            2.25,
            0.67,
            facecolor=BLUE,
            edgecolor=BLUE,
            alpha=0.10,
            linewidth=2.2,
            zorder=4,
        )
    )
    ax.add_patch(
        Ellipse(
            (cx, y_low),
            2.25,
            0.67,
            fill=False,
            edgecolor=BLUE,
            linewidth=2.1,
            zorder=6,
        )
    )
    ax.text(3.93, 1.37, r"$S_t$", color=BLUE, fontsize=16, ha="left", va="center")

    # Source position and a short arrow indicating its motion.
    ax.scatter([4.10], [3.25], s=62, color=GREEN, zorder=7)
    move = FancyArrowPatch(
        (3.72, 3.38),
        (4.33, 3.12),
        connectionstyle="arc3,rad=-0.35",
        arrowstyle="->",
        mutation_scale=11,
        color=GREEN,
        linewidth=1.7,
        zorder=6,
    )
    ax.add_patch(move)
    ax.text(4.13, 3.60, r"source: $r_1=A(t)$", color=GREEN, fontsize=13,
            ha="center", va="bottom")

    ax.text(1.10, 3.69, "source end", fontsize=15, color="#303438",
            ha="left", va="center")
    ax.text(1.10, 0.61, "observer end", fontsize=15, color="#303438",
            ha="left", va="center")
    ax.text(3.43, 2.15, r"$r_1=R\ \sim\ r_2=R$", fontsize=13, color=GRAY,
            ha="left", va="center")
    ax.text(0.20, 4.15, "(a) spatial section", fontsize=14.5,
            color="#303438", fontweight="bold", ha="left", va="center")


def draw_spacetime_panel(ax):
    """Compact radial projection showing the observer-side worldtube."""
    x_left, x_right = 5.70, 9.72
    x_throat, x_measure = 7.18, 8.30
    t1, t2 = 0.92, 3.60

    ax.text(5.55, 4.15, "(b) spacetime history", fontsize=14.5,
            color="#303438", fontweight="bold", ha="left", va="center")

    # Time and radial axes/cuts.
    arrow(ax, (5.65, 0.66), (5.65, 3.98), color=GRAY, scale=11)
    ax.text(5.65, 4.02, r"$t$", fontsize=16, color=GRAY, ha="center", va="bottom")
    arrow(ax, (x_left, t1), (x_right, t1), color=LIGHT_GRAY, scale=9, style="<->", zorder=1)
    arrow(ax, (x_left, t2), (x_right, t2), color=LIGHT_GRAY, scale=9, style="<->", zorder=1)
    ax.text(5.78, t1 + 0.12, r"$t=t_1$", color=GRAY, fontsize=13,
            ha="left", va="bottom")
    ax.text(5.78, t2 + 0.12, r"$t=t_2$", color=GRAY, fontsize=13,
            ha="left", va="bottom")
    ax.text(9.68, t1 - 0.13, r"$\rho$", color=GRAY, fontsize=15,
            ha="right", va="top")

    # Throat history.
    ax.plot([x_throat, x_throat], [t1 - 0.20, t2 + 0.20], color=GRAY,
            linewidth=1.2, linestyle=(0, (4, 4)), zorder=2)
    ax.scatter([x_throat, x_throat], [t1, t2], s=22, color=GRAY, zorder=4)
    ax.text(x_throat + 0.09, (t1 + t2) / 2, "throat", color=GRAY,
            fontsize=12.5, rotation=90, ha="left", va="center")

    # Source worldline remains to the source side of the throat.
    ys = np.linspace(t1, t2, 240)
    phase = 2.0 * np.pi * (ys - t1) / (t2 - t1)
    xs = 6.48 + 0.20 * np.sin(phase + 0.35)
    ax.plot(xs, ys, color=GREEN, linewidth=2.0, zorder=5)
    ax.scatter([xs[58], xs[185]], [ys[58], ys[185]], s=27, color=GREEN, zorder=6)
    ax.text(6.45, 2.28, "source", color=GREEN, fontsize=12.5,
            ha="center", va="center")

    # Observer-side measuring worldtube.
    ax.add_patch(Rectangle((x_measure - 0.08, t1), 0.16, t2 - t1,
                           facecolor=BLUE, edgecolor="none", alpha=0.16, zorder=2))
    ax.plot([x_measure, x_measure], [t1, t2], color=BLUE, linewidth=2.0, zorder=5)
    for y, label, dy in [(t1, r"$S_{t_1}$", -0.17), (t2, r"$S_{t_2}$", 0.16)]:
        ax.add_patch(Ellipse((x_measure, y), 0.42, 0.16, facecolor="white",
                             edgecolor=BLUE, linewidth=1.9, zorder=6))
        ax.text(x_measure + 0.27, y + dy, label, color=BLUE, fontsize=14,
                ha="left", va="center")
    ax.text(8.66, 2.53, r"$\mathcal{T}=\bigcup_t S_t$", color=BLUE,
            fontsize=15.5, ha="left", va="center")
    ax.text(8.66, 2.13, r"no current crosses $\mathcal{T}$", color=GREEN,
            fontsize=12.5, ha="left", va="center")
    ax.text(8.25, 0.43, r"$Q[S_{t_2}]=Q[S_{t_1}]$", color=BLUE,
            fontsize=15, ha="center", va="center")


def main():
    plt.rcParams.update(
        {
            "font.family": "serif",
            "font.serif": ["STIX Two Text", "STIXGeneral", "DejaVu Serif"],
            "mathtext.fontset": "stix",
        }
    )
    fig, ax = plt.subplots(figsize=(10.0, 4.5))
    ax.set_xlim(0.0, 10.0)
    ax.set_ylim(0.20, 4.38)
    ax.axis("off")
    draw_spatial_panel(ax)
    draw_spacetime_panel(ax)
    fig.tight_layout(pad=0.15)
    out = Path("figures/fig_worldtube_stokes")
    fig.savefig(out.with_suffix(".pdf"), bbox_inches="tight")
    fig.savefig(out.with_suffix(".png"), dpi=220, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
