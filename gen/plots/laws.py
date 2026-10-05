"""How time, energy and memory grow with the group size K, each fitted as K^b."""

from pathlib import Path
from typing import Literal

from gen.artifacts import plots

_DIMENSIONS: tuple[Literal["time", "energy", "vram"], ...] = ("time", "energy", "vram")

ARTIFACTS = plots(*(f"tradeoff_{d}_law" for d in _DIMENSIONS))


def render(out_dir: Path) -> None:
    from gen.core.tradeoffs import law

    for dimension in _DIMENSIONS:
        law(out_dir, dimension)
