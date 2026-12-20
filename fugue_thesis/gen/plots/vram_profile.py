"""On what share of the campaign each strategy reaches a given memory ratio."""

from pathlib import Path

from fugue_thesis.gen.artifacts import plots

ARTIFACTS = plots("tradeoff_profile_vram")


def render(out_dir: Path) -> None:
    from fugue_thesis.gen.core.tradeoffs import vram_profile

    vram_profile(out_dir)
