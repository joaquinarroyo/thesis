"""The unified model's ablation, rung by rung, per experiment."""

from pathlib import Path

from gen.artifacts import tables

ARTIFACTS = tables("table_ablation")


def render(out_dir: Path) -> None:
    from gen.core.features import table

    table(out_dir)
