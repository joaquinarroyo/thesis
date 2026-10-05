"""What pruning costs in quality, compared inside Ray."""

from pathlib import Path

from gen.artifacts import tables
from gen.core.summaries import pruning_cost_table

ARTIFACTS = tables("table_pruning_cost")


def render(out_dir: Path) -> None:
    pruning_cost_table(out_dir)
