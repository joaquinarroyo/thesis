"""Peak device memory per group, for the two workload types the chapter shows."""

from pathlib import Path

from gen.artifacts import plots
from gen.core.comparison import workload_bars

ARTIFACTS = plots(
    "workload/vram_peak_ensemble",
    "workload/vram_peak_hpo",
)


def render(out_dir: Path) -> None:
    workload_bars(
        out_dir,
        "vram_peak",
        (
            "ensemble",
            "hpo",
        ),
    )
