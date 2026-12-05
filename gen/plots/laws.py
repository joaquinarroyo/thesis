"""How time and energy grow with the group size K, each fitted as K^b.

Memory is fitted as a + b·K instead: see :mod:`gen.plots.memory_law`.
"""

from pathlib import Path
from typing import Literal

from gen.artifacts import plots

_DIMENSIONS: tuple[Literal["time", "energy"], ...] = ("time", "energy")

ARTIFACTS = plots(*(f"tradeoff_{d}_law" for d in _DIMENSIONS))


def render(out_dir: Path) -> None:
    from gen.core.tradeoffs import law

    for dimension in _DIMENSIONS:
        law(out_dir, dimension)
