"""Utilisation against time for every un-compiled run, one panel per size class."""

from pathlib import Path

from gen.artifacts import plots

ARTIFACTS = plots("workload_nocompile/scatter_util_vs_time")


def render(out_dir: Path) -> None:
    from gen.core.comparison import workload_scatter

    workload_scatter(out_dir, "util_vs_time")
