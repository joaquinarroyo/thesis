"""On what share of the campaign each strategy reaches a given memory ratio."""

from pathlib import Path

from gen.artifacts import plots
from gen.core.tradeoffs import vram_profile

ARTIFACTS = plots("tradeoff_profile_vram")


def render(out_dir: Path) -> None:
    vram_profile(out_dir)
