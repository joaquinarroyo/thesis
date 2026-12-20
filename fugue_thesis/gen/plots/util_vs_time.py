"""Utilisation against time for every run, compiled ones hatched, one panel per size class.

The artifact keeps its ``workload_nocompile/`` path so the document's include does not move."""

from pathlib import Path

from fugue_thesis.gen.artifacts import plots

ARTIFACTS = plots("workload_nocompile/scatter_util_vs_time")


def render(out_dir: Path) -> None:
    from fugue_thesis.gen.core.comparison import workload_scatter

    workload_scatter(out_dir)
