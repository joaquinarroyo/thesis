"""Mean device utilisation per group, for each workload type."""

from pathlib import Path

from fugue_thesis.gen.artifacts import plots

_WORKLOADS = ("ensemble", "cv", "hpo")

ARTIFACTS = plots(*(f"workload/gpu_util_{w}" for w in _WORKLOADS))


def render(out_dir: Path) -> None:
    from fugue_thesis.gen.core.comparison import workload_bars

    workload_bars(out_dir, "gpu_util", _WORKLOADS)
