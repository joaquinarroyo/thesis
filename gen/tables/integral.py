"""Every dimension side by side per strategy: the synthesis of the chapter."""

from pathlib import Path

from gen.artifacts import tables

ARTIFACTS = tables("table_integral")


def render(out_dir: Path) -> None:
    from gen.core.summaries import integral_table

    integral_table(out_dir)
