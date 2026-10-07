"""What each rung of the unified model's ablation is worth over the one it extends."""

from pathlib import Path

from gen.artifacts import plots

ARTIFACTS = plots("ablation/ablation_speedup")


def render(out_dir: Path) -> None:
    from gen.core.features import speedup_figure

    speedup_figure(out_dir)
