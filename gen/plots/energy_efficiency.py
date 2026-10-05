"""Samples per joule relative to the sequential baseline, per workload type."""

from pathlib import Path

from gen.artifacts import plots
from gen.core.comparison import workload_bars

ARTIFACTS = plots(
    "workload/energy_efficiency_ensemble",
    "workload/energy_efficiency_cv",
    "workload/energy_efficiency_hpo",
)


def render(out_dir: Path) -> None:
    workload_bars(
        out_dir,
        "energy_efficiency",
        (
            "ensemble",
            "cv",
            "hpo",
        ),
    )
