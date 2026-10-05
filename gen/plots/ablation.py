"""What each rung of the unified model's ablation is worth over the one it extends."""

from pathlib import Path

from gen.artifacts import plots
from gen.core.features import speedup_figure

ARTIFACTS = plots("ablation/ablation_speedup")


def render(out_dir: Path) -> None:
    speedup_figure(out_dir)
