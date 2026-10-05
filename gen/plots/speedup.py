"""Speedup against the sequential baseline, one figure per workload type."""

from pathlib import Path

from gen.artifacts import plots
from gen.core.comparison import workload_bars

ARTIFACTS = plots(
    "workload/speedup_ensemble",
    "workload/speedup_cv",
    "workload/speedup_hpo",
)


def render(out_dir: Path) -> None:
    workload_bars(
        out_dir,
        "speedup",
        (
            "ensemble",
            "cv",
            "hpo",
        ),
    )
