"""Mean power against time relative to the baseline, with energy isocurves."""

from pathlib import Path

from gen.artifacts import plots
from gen.core.tradeoffs import power_time

ARTIFACTS = plots("tradeoff_power_time")


def render(out_dir: Path) -> None:
    power_time(out_dir)
