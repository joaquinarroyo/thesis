"""Utilisation against time for every un-compiled run, one panel per size class."""

from pathlib import Path

from gen.artifacts import plots
from gen.core.comparison import workload_scatter

ARTIFACTS = plots("workload_nocompile/scatter_util_vs_time")


def render(out_dir: Path) -> None:
    workload_scatter(out_dir, "util_vs_time")
