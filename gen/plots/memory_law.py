"""How memory grows with the group size K, fitted as a + b·K per model."""

from pathlib import Path

from gen.artifacts import plots

ARTIFACTS = plots("tradeoff_vram_law")


def render(out_dir: Path) -> None:
    from gen.core.memory_law import plot

    plot(out_dir)
