"""Energy against peak memory for every un-compiled run, as one cloud."""

from pathlib import Path

from gen.artifacts import plots

ARTIFACTS = plots("workload_nocompile/energy_vs_vram")


def render(out_dir: Path) -> None:
    from gen.core.comparison import workload_scatter

    workload_scatter(out_dir, "energy_vs_vram")
