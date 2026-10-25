#!/usr/bin/env python3
"""Russian-labelled rendering of the v8 fixed-monopole-flux figure."""

import inspect
from pathlib import Path

from matplotlib.axes import Axes

import make_thinshell_fixed_monopole_flux_v7 as base


_project_dir = Path(__file__).resolve().parent.parent
base.OUT_PNG = _project_dir / "figures/fig_thinshell_fixed_monopole_flux_v8_ru.png"
base.OUT_PDF = _project_dir / "figures/fig_thinshell_fixed_monopole_flux_v8_ru.pdf"

_original_text = Axes.text
_original_draw_panel = base.draw_panel


def _text_ru(self, x, y, text, *args, **kwargs):
    if text == "throat":
        text = "горловина"
    return _original_text(self, x, y, text, *args, **kwargs)


def _draw_panel_ru(
    ax,
    r,
    theta,
    psi,
    levels,
    extra_levels,
    title,
    has_charge,
    colors=None,
):
    title = {
        "observer end": "сторона наблюдателя",
        "source end": "сторона источника",
    }.get(title, title)
    args = (ax, r, theta, psi, levels, extra_levels, title, has_charge)
    if "colors" in inspect.signature(_original_draw_panel).parameters:
        return _original_draw_panel(*args, colors=colors)
    return _original_draw_panel(*args)


Axes.text = _text_ru
base.draw_panel = _draw_panel_ru


if __name__ == "__main__":
    base.main()
