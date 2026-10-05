"""Energy against peak memory for every un-compiled run, as one cloud."""

from pathlib import Path

from gen.artifacts import plots
from gen.core.comparison import workload_scatter

ARTIFACTS = plots("workload_nocompile/energy_vs_vram")


def render(out_dir: Path) -> None:
    workload_scatter(out_dir, "energy_vs_vram")
