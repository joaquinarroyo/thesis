"""Mean power against time relative to the baseline, with energy isocurves."""

from pathlib import Path

from gen.artifacts import plots

ARTIFACTS = plots("tradeoff_power_time")


def render(out_dir: Path) -> None:
    from gen.core.tradeoffs import power_time

    power_time(out_dir)
