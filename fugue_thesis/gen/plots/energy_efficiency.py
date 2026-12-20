"""Samples per joule relative to the sequential baseline, per workload type."""

from pathlib import Path

from fugue_thesis.gen.artifacts import plots

_WORKLOADS = ("ensemble", "cv", "hpo")

ARTIFACTS = plots(*(f"workload/energy_efficiency_{w}" for w in _WORKLOADS))


def render(out_dir: Path) -> None:
    from fugue_thesis.gen.core.comparison import workload_bars

    workload_bars(out_dir, "energy_efficiency", _WORKLOADS)
