"""Every dimension side by side per strategy: the synthesis of the chapter."""

from pathlib import Path

from gen.artifacts import tables
from gen.core.summaries import integral_table

ARTIFACTS = tables("table_integral")


def render(out_dir: Path) -> None:
    integral_table(out_dir)
