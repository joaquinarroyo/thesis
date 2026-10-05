"""The unified model's ablation, rung by rung, per experiment."""

from pathlib import Path

from gen.artifacts import tables
from gen.core.features import table

ARTIFACTS = tables("table_ablation")


def render(out_dir: Path) -> None:
    table(out_dir)
