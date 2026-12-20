"""Tests for fugue_thesis.gen.cli: choosing generators, promoting, and checking the result.

Run against a repository laid out in a temporary directory, with two fake
generators standing in for the registry, so nothing here reads the results or
draws a figure. What is under test is the bookkeeping: that a hand-edited
official copy, two renders mixed in the document, or a figure nobody includes
are reported, and that ``promote`` refuses to produce the mix in the first
place.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pytest

import fugue_thesis.gen.core.results
from fugue_thesis.gen import artifacts, cli
from fugue_thesis.gen.artifacts import Artifact, plots, tables


class FakeGenerator:
    """A generator that writes a fixed payload for each of its artifacts."""

    def __init__(self, name: str, arts: tuple[Artifact, ...]) -> None:
        self.__name__ = name
        self.ARTIFACTS = arts
        self.payload = b"v1"

    def render(self, out_dir: Path) -> None:
        for artifact in self.ARTIFACTS:
            target = out_dir / artifact.file
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(self.payload + artifact.name.encode())


SPEEDUP = FakeGenerator(
    "fugue_thesis.gen.plots.speedup",
    plots("workload/speedup_ensemble", "workload/speedup_cv"),
)
HPO = FakeGenerator("fugue_thesis.gen.tables.hpo", tables("table_hpo"))

DOCUMENT = r"""
\includegraphics[width=\linewidth]{workload/speedup_ensemble.png}
\includegraphics{workload/speedup_cv.png}
\input{src/table_hpo.tex}
"""


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A repository with the two fake generators and a chapter that uses them."""
    monkeypatch.setattr(cli, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(cli, "MANIFEST", tmp_path / "gen" / "promoted.json")
    monkeypatch.setattr(cli, "RENDERED", tmp_path / "preview" / "rendered.json")
    monkeypatch.setattr(cli, "DOCUMENT_DIR", tmp_path / "document")
    monkeypatch.setattr(artifacts, "PREVIEW_DIR", tmp_path / "preview")
    monkeypatch.setitem(artifacts._OFFICIAL_DIR, "plot", tmp_path / "figs")
    monkeypatch.setitem(artifacts._OFFICIAL_DIR, "table", tmp_path / "document" / "src")
    monkeypatch.setattr(cli, "GENERATORS", (SPEEDUP, HPO))
    monkeypatch.setattr(fugue_thesis.gen.core.results, "fingerprint", lambda: "data-1")
    for fake in (SPEEDUP, HPO):
        monkeypatch.setattr(fake, "payload", b"v1")
    chapter = tmp_path / "document" / "src" / "chapter.tex"
    chapter.parent.mkdir(parents=True)
    chapter.write_text(DOCUMENT, encoding="utf-8")
    return tmp_path


def _run(command: str, *targets: str) -> int:
    run = {
        "preview": cli.cmd_preview,
        "promote": cli.cmd_promote,
        "check": cli.cmd_check,
    }[command]
    return run(argparse.Namespace(targets=list(targets)))


def _published(repo: Path) -> None:
    assert _run("preview") == 0
    assert _run("promote") == 0


# ── select ───────────────────────────────────────────────────────────────────


def test_no_target_selects_every_generator(repo: Path) -> None:
    assert cli.select([]) == [SPEEDUP, HPO]


def test_a_generator_is_selected_by_its_short_name(repo: Path) -> None:
    assert cli.select(["plots.speedup"]) == [SPEEDUP]


def test_an_artifact_selects_the_generator_that_writes_it(repo: Path) -> None:
    assert cli.select(["workload/speedup_cv"]) == [SPEEDUP]


def test_a_kind_selects_every_generator_of_it(repo: Path) -> None:
    assert cli.select(["tables"]) == [HPO]


def test_the_selection_keeps_registry_order_and_no_duplicates(repo: Path) -> None:
    assert cli.select(["table_hpo", "plots", "plots.speedup"]) == [SPEEDUP, HPO]


def test_an_unknown_target_names_itself(repo: Path) -> None:
    with pytest.raises(SystemExit, match="nothing is called 'nope'"):
        cli.select(["nope"])


# ── preview and promote ──────────────────────────────────────────────────────


def test_a_published_render_passes_the_check(repo: Path) -> None:
    _published(repo)
    assert (repo / "figs" / "workload" / "speedup_cv.png").exists()
    assert (repo / "document" / "src" / "table_hpo.tex").exists()
    assert cli.problems() == []
    assert _run("check") == 0


def test_a_generator_that_skips_an_artifact_fails_the_preview(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def writes_nothing(out_dir: Path) -> None:
        pass

    monkeypatch.setattr(HPO, "render", writes_nothing)
    with pytest.raises(SystemExit, match="did not write table_hpo"):
        _run("preview", "tables")


def test_a_generator_that_writes_more_than_it_declares_fails_the_preview(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """An undeclared file would never be promoted nor checked."""
    declared = HPO.render

    def writes_one_more(out_dir: Path) -> None:
        declared(out_dir)
        (out_dir / "table_base_multi_model.tex").write_text("x", encoding="utf-8")

    monkeypatch.setattr(HPO, "render", writes_one_more)
    with pytest.raises(SystemExit, match="does not declare: table_base_multi_model"):
        _run("preview", "tables")


def test_a_table_preview_may_leave_its_standalone_and_pdf(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The preview PDF and its source are part of a table, not extra files."""
    declared = HPO.render

    def with_pdf(out_dir: Path) -> None:
        declared(out_dir)
        (out_dir / "table_hpo.pdf").write_bytes(b"%PDF")

    monkeypatch.setattr(HPO, "render", with_pdf)
    assert _run("preview", "tables") == 0


def test_a_preview_from_other_results_is_not_promoted(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    assert _run("preview") == 0
    monkeypatch.setattr(fugue_thesis.gen.core.results, "fingerprint", lambda: "data-2")
    with pytest.raises(SystemExit, match="not drawn from the current results"):
        _run("promote")


def test_a_preview_edited_after_it_was_drawn_is_not_promoted(repo: Path) -> None:
    assert _run("preview") == 0
    (repo / "preview" / "tables" / "table_hpo.tex").write_text("tweaked")
    with pytest.raises(SystemExit, match="changed after it was drawn"):
        _run("promote")


def test_a_missing_preview_is_refused_before_anything_is_copied(repo: Path) -> None:
    """Copying the first artifacts and failing on the last would leave official
    copies the manifest does not record."""
    assert _run("preview") == 0
    (repo / "preview" / "tables" / "table_hpo.tex").unlink()
    with pytest.raises(SystemExit, match="table_hpo has no preview"):
        _run("promote", "plots", "tables")
    assert not (repo / "figs").exists()


def test_a_retired_artifact_does_not_hold_a_new_render_back(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _published(repo)
    manifest = cli._read_json(cli.MANIFEST)
    manifest["workload/speedup_old"] = {"render": "data-1", "sha256": "x"}
    cli._write_json(cli.MANIFEST, manifest)
    monkeypatch.setattr(fugue_thesis.gen.core.results, "fingerprint", lambda: "data-2")
    _published(repo)
    assert "workload/speedup_old" not in cli._read_json(cli.MANIFEST)
    assert cli.problems() == []


def test_promoting_part_of_a_new_render_is_refused(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """New results, one figure promoted: the document would quote two renders."""
    _published(repo)
    monkeypatch.setattr(fugue_thesis.gen.core.results, "fingerprint", lambda: "data-2")
    assert _run("preview", "tables") == 0
    with pytest.raises(SystemExit, match="would mix two renders"):
        _run("promote", "tables")
    # Refused before anything was copied.
    assert cli.problems() == []


def test_promoting_all_of_a_new_render_is_allowed(
    repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _published(repo)
    monkeypatch.setattr(fugue_thesis.gen.core.results, "fingerprint", lambda: "data-2")
    _published(repo)
    assert cli.problems() == []


# ── check ────────────────────────────────────────────────────────────────────


def test_an_official_copy_edited_by_hand_is_reported(repo: Path) -> None:
    _published(repo)
    (repo / "document" / "src" / "table_hpo.tex").write_text("tweaked")
    found = cli.problems()
    assert any("table_hpo" in p and "edited by hand" in p for p in found)
    assert _run("check") == 1


def test_a_missing_official_copy_is_reported(repo: Path) -> None:
    _published(repo)
    (repo / "figs" / "workload" / "speedup_cv.png").unlink()
    assert any("speedup_cv" in p and "missing" in p for p in cli.problems())


def test_an_artifact_never_promoted_is_reported(repo: Path) -> None:
    assert _run("preview") == 0
    assert _run("promote", "plots") == 0
    assert "table_hpo: never promoted" in cli.problems()


def test_official_copies_from_two_renders_are_reported(repo: Path) -> None:
    """A manifest edited around ``promote``'s refusal still fails the check."""
    _published(repo)
    manifest = cli._read_json(cli.MANIFEST)
    manifest["table_hpo"]["render"] = "data-0"
    cli._write_json(cli.MANIFEST, manifest)
    assert any("2 different results" in p for p in cli.problems())


def test_a_generated_figure_the_document_does_not_include_is_reported(
    repo: Path,
) -> None:
    _published(repo)
    chapter = repo / "document" / "src" / "chapter.tex"
    chapter.write_text(DOCUMENT.replace("speedup_cv.png", "elsewhere.png"))
    found = cli.problems()
    assert "workload/speedup_cv: generated but the document never includes it" in (
        found
    )


def test_an_included_table_nobody_generates_is_reported(repo: Path) -> None:
    _published(repo)
    chapter = repo / "document" / "src" / "chapter.tex"
    chapter.write_text(DOCUMENT + "\\input{src/table_orphan.tex}\n")
    assert (
        "table_orphan: the document includes it but no generator writes it"
        in cli.problems()
    )


def test_a_hand_made_image_is_not_claimed_by_the_generators(repo: Path) -> None:
    """The logo is a figure the document includes and nothing generates."""
    _published(repo)
    chapter = repo / "document" / "src" / "chapter.tex"
    chapter.write_text(DOCUMENT + "\\includegraphics{logo-unr.png}\n")
    assert cli.problems() == []


def test_references_read_figures_and_generated_tables_only(repo: Path) -> None:
    chapter = repo / "document" / "src" / "chapter.tex"
    chapter.write_text(DOCUMENT + "\\input{src/methods.tex}\n")
    assert cli.references() == {
        "workload/speedup_ensemble",
        "workload/speedup_cv",
        "table_hpo",
    }


# ── references ───────────────────────────────────────────────────────────────


def test_a_commented_out_figure_is_not_included(repo: Path) -> None:
    """Dropping a figure with ``%`` drops it from the document."""
    _published(repo)
    chapter = repo / "document" / "src" / "chapter.tex"
    chapter.write_text(
        DOCUMENT.replace(
            r"\includegraphics{workload/speedup_cv.png}",
            r"% \includegraphics{workload/speedup_cv.png}",
        ),
        encoding="utf-8",
    )
    assert "workload/speedup_cv" not in cli.references()
    assert any("speedup_cv" in p and "never includes" in p for p in cli.problems())


def test_an_escaped_percent_is_not_a_comment(repo: Path) -> None:
    chapter = repo / "document" / "src" / "chapter.tex"
    chapter.write_text(
        r"50\,\% \includegraphics{workload/speedup_cv.png}", encoding="utf-8"
    )
    assert "workload/speedup_cv" in cli.references()


def test_a_figure_named_without_its_extension_is_included(repo: Path) -> None:
    chapter = repo / "document" / "src" / "chapter.tex"
    chapter.write_text(r"\includegraphics{workload/speedup_cv}", encoding="utf-8")
    assert "workload/speedup_cv" in cli.references()


def test_official_copies_from_older_generators_are_reported(repo: Path) -> None:
    """CI has no results to redraw with, but it can tell the code moved on."""
    _published(repo)
    manifest = cli._read_json(cli.MANIFEST)
    manifest["table_hpo"]["code"] = "older"
    cli._write_json(cli.MANIFEST, manifest)
    assert any("generators changed" in p for p in cli.problems())
