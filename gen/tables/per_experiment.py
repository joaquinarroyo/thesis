"""Every metric per experiment and strategy, both compile configurations.

One table per workload type: the ensembles, the cross-validations, and the
sweeps, which keep every scheduler as its own row.
"""

from pathlib import Path

from gen.artifacts import tables
from gen.core.comparison import base_tables, hpo_table

ARTIFACTS = tables("table_base_ensemble", "table_base_cv", "table_hpo")


def render(out_dir: Path) -> None:
    base_tables(out_dir)
    hpo_table(out_dir)
