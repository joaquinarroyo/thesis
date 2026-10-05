"""Mean device utilisation per group, for the two workload types the chapter shows."""

from pathlib import Path

from gen.artifacts import plots
from gen.core.comparison import workload_bars

ARTIFACTS = plots(
    "workload/gpu_util_ensemble",
    "workload/gpu_util_hpo",
)


def render(out_dir: Path) -> None:
    workload_bars(
        out_dir,
        "gpu_util",
        (
            "ensemble",
            "hpo",
        ),
    )
