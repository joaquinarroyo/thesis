"""Mean power against time relative to the baseline, with energy isocurves."""

from pathlib import Path

from fugue_thesis.gen.artifacts import plots

ARTIFACTS = plots("tradeoff_power_time")


def render(out_dir: Path) -> None:
    from fugue_thesis.gen.core.tradeoffs import power_time

    power_time(out_dir)
