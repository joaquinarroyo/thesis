"""Accuracy and loss against the baseline, without and with compile.

Drawn as one family because each pair shares its vertical range.
"""

from pathlib import Path

from gen.artifacts import plots

ARTIFACTS = plots(
    "quality_accuracy",
    "quality_accuracy_compile",
    "quality_loss",
    "quality_loss_compile",
)


def render(out_dir: Path) -> None:
    from gen.core.quality import generate

    generate(out_dir)
