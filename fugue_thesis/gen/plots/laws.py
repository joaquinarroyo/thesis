"""How time and energy grow with the group size K, each fitted as K^b.

Memory has its own law, V ≈ s·K·V1, in :mod:`fugue_thesis.gen.tables.memory_law`.
"""

from pathlib import Path
from typing import Literal

from fugue_thesis.gen.artifacts import plots

_DIMENSIONS: tuple[Literal["time", "energy"], ...] = ("time", "energy")

ARTIFACTS = plots(*(f"tradeoff_{d}_law" for d in _DIMENSIONS))


def render(out_dir: Path) -> None:
    from fugue_thesis.gen.core.tradeoffs import law

    for dimension in _DIMENSIONS:
        law(out_dir, dimension)
