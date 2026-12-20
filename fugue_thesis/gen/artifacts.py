"""What the generators produce, and where each output lives.

An artifact is one file the document includes: a figure under ``fugue_thesis/figs/`` or a
table under ``document/src/``. ``gen preview`` writes it under ``preview/``,
which is not versioned; ``gen promote`` copies it to its official path, which
is the one the ``.tex`` references.

A generator is a module of :mod:`fugue_thesis.gen.plots` or :mod:`fugue_thesis.gen.tables` that names
the artifacts it writes and draws them all in one call. Some figures are drawn
in families — one per workload type, or a pair that shares a vertical range —
and the family is one module.
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from pathlib import Path
from typing import Literal, Protocol

from fugue_thesis.gen.campaign import PLUGIN_DIR, REPO_ROOT

Kind = Literal["plot", "table"]

PREVIEW_DIR = REPO_ROOT / "preview"
CATALOGUE_SOURCE = PLUGIN_DIR / "catalogue.py"
_OFFICIAL_DIR: dict[Kind, Path] = {
    "plot": PLUGIN_DIR / "figs",
    "table": REPO_ROOT / "document" / "src",
}
_SUFFIX: dict[Kind, str] = {"plot": ".png", "table": ".tex"}

#: What a table's preview PDF is compiled from, before it takes the table's
#: own stem: ``table_hpo_standalone.tex`` becomes ``table_hpo.pdf``.
STANDALONE = "_standalone"


@dataclass(frozen=True)
class Artifact:
    #: Path below the kind's directory, without extension:
    #: ``workload/speedup_ensemble`` or ``table_hpo``.
    name: str
    kind: Kind

    @property
    def file(self) -> Path:
        return Path(self.name + _SUFFIX[self.kind])

    @property
    def preview(self) -> Path:
        return preview_dir(self.kind) / self.file

    @property
    def official(self) -> Path:
        return _OFFICIAL_DIR[self.kind] / self.file

    @property
    def preview_files(self) -> tuple[Path, ...]:
        """Every file a preview of this artifact may leave: itself, and for a
        table the standalone source and the PDF compiled from it."""
        if self.kind == "plot":
            return (self.preview,)
        stem = self.preview.with_suffix("")
        return (
            self.preview,
            stem.with_suffix(".pdf"),
            stem.with_name(stem.name + STANDALONE + ".tex"),
        )


def code_hash() -> str:
    """A short hash over every generator's source.

    Half of what names a render, and the half ``gen check`` can recompute
    without the results: an official copy promoted before the code changed is
    stale even when the data is not. ``fugue_thesis/catalogue.py`` counts as
    code: the generators read the campaign's definition from it.
    """
    package = Path(__file__).resolve().parent
    digest = hashlib.sha256()
    for source in sorted(package.rglob("*.py")):
        digest.update(str(source.relative_to(package)).encode())
        digest.update(source.read_bytes())
    # The experiments and the ablation the generators read are data, but they
    # name what a figure shows as much as the code does.
    digest.update(CATALOGUE_SOURCE.read_bytes())
    return digest.hexdigest()[:16]


def preview_dir(kind: Kind) -> Path:
    """Where a generator of this kind writes: ``preview/plots`` or ``preview/tables``."""
    return PREVIEW_DIR / f"{kind}s"


def plots(*names: str) -> tuple[Artifact, ...]:
    return tuple(Artifact(name, "plot") for name in names)


def tables(*names: str) -> tuple[Artifact, ...]:
    return tuple(Artifact(name, "table") for name in names)


class Generator(Protocol):
    """A module of :mod:`fugue_thesis.gen.plots` or :mod:`fugue_thesis.gen.tables`."""

    __name__: str
    ARTIFACTS: tuple[Artifact, ...]

    def render(self, out_dir: Path) -> None:
        """Write every artifact in ``ARTIFACTS`` below *out_dir*."""
        ...
