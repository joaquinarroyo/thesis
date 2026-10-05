"""How time, energy and memory grow with the group size K, each fitted as K^b."""

from pathlib import Path

from gen.artifacts import plots
from gen.core.tradeoffs import law

ARTIFACTS = plots("tradeoff_time_law", "tradeoff_energy_law", "tradeoff_vram_law")


def render(out_dir: Path) -> None:
    law(out_dir, "time")
    law(out_dir, "energy")
    law(out_dir, "vram")
