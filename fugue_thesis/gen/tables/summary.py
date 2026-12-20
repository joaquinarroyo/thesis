"""Each dimension aggregated per strategy, over every run and per workload type."""

from pathlib import Path

from fugue_thesis.gen.artifacts import tables

_DIMENSIONS = ("speedup", "energy", "vram", "util")

ARTIFACTS = tables(*(f"table_summary_{d}" for d in _DIMENSIONS))


def render(out_dir: Path) -> None:
    from fugue_thesis.gen.core.summaries import summary_table

    for dimension in _DIMENSIONS:
        summary_table(out_dir, dimension)
