"""Speedup against the sequential baseline, one figure per workload type."""

from pathlib import Path

from fugue_thesis.gen.artifacts import plots

_WORKLOADS = ("ensemble", "cv", "hpo")

ARTIFACTS = plots(*(f"workload/speedup_{w}" for w in _WORKLOADS))


def render(out_dir: Path) -> None:
    from fugue_thesis.gen.core.comparison import workload_bars

    workload_bars(out_dir, "speedup", _WORKLOADS)
