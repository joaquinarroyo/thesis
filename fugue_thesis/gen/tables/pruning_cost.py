"""What pruning costs in quality, compared inside Ray."""

from pathlib import Path

from fugue_thesis.gen.artifacts import tables

ARTIFACTS = tables("table_pruning_cost")


def render(out_dir: Path) -> None:
    from fugue_thesis.gen.core.summaries import pruning_cost_table

    pruning_cost_table(out_dir)
