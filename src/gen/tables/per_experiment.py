"""Every metric per experiment and strategy, both compile configurations.

One table per workload type: the ensembles, the cross-validations, and the
sweeps, which keep every scheduler as its own row.
"""

from pathlib import Path

from gen.artifacts import tables

_UNSCHEDULED = ("ensemble", "cv")

ARTIFACTS = tables(*(f"table_base_{w}" for w in _UNSCHEDULED), "table_hpo")


def render(out_dir: Path) -> None:
    from gen.core.comparison import base_tables, hpo_table

    base_tables(out_dir, _UNSCHEDULED)
    hpo_table(out_dir)
