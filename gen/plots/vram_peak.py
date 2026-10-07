"""Peak device memory per group, for the two workload types the chapter shows."""

from pathlib import Path

from gen.artifacts import plots

_WORKLOADS = ("ensemble", "hpo")

ARTIFACTS = plots(*(f"workload/vram_peak_{w}" for w in _WORKLOADS))


def render(out_dir: Path) -> None:
    from gen.core.comparison import workload_bars

    workload_bars(out_dir, "vram_peak", _WORKLOADS)
