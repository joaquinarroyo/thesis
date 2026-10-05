"""What compiling did to each strategy, against how long there was to amortise it."""

from pathlib import Path

from gen.artifacts import plots
from gen.core.interaction import generate

ARTIFACTS = plots("interaction/compile_effect")


def render(out_dir: Path) -> None:
    generate(out_dir)
