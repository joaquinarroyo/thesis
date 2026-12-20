"""What compiling did to each strategy, against how long there was to amortise it."""

from pathlib import Path

from fugue_thesis.gen.artifacts import plots

ARTIFACTS = plots("interaction/compile_effect")


def render(out_dir: Path) -> None:
    from fugue_thesis.gen.core.interaction import generate

    generate(out_dir)
