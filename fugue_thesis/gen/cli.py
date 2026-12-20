"""``gen``: draw the document's figures and tables, look at them, promote them.

    gen list                     every artifact and whether its official copy is current
    gen preview [TARGET ...]     draw into preview/ (not versioned)
    gen promote [TARGET ...]     copy previews to fugue_thesis/figs/ and document/src/, record them
    gen check                    the official copies are what was promoted, from one render

A TARGET is a generator (``plots.speedup``), an artifact (``workload/speedup_cv``),
or a kind (``plots``, ``tables``). No target means every one.

``promote`` records in ``gen/promoted.json`` the hash of each file and of the
render it came from: the results and the generators' code together. Official
copies from two renders — figures from one campaign state or one calculation,
numbers in the text from another — are what this exists to stop, so ``check``
fails on them and ``promote`` refuses to create them.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from fugue_thesis.gen.artifacts import (
    PREVIEW_DIR,
    Artifact,
    Generator,
    code_hash,
    preview_dir,
)
from fugue_thesis.gen.campaign import PLUGIN_DIR, REPO_ROOT
from fugue_thesis.gen.registry import GENERATORS, HAND_MADE, short_name

MANIFEST = PLUGIN_DIR / "gen" / "promoted.json"
#: Which results each preview was drawn from, written by ``preview``.
RENDERED = PREVIEW_DIR / "rendered.json"
DOCUMENT_DIR = REPO_ROOT / "document"


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _read_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return data


def _write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(dict(sorted(data.items())), indent=2, ensure_ascii=False)
    path.write_text(text + "\n", encoding="utf-8")


def select(targets: Sequence[str]) -> list[Generator]:
    """The generators *targets* name, in registry order."""
    if not targets:
        return list(GENERATORS)
    chosen: set[str] = set()
    for target in targets:
        kind = {"plots": "plot", "tables": "table"}.get(target)
        hits = {
            gen.__name__
            for gen in GENERATORS
            if short_name(gen) == target
            or any(a.name == target for a in gen.ARTIFACTS)
            or (kind is not None and gen.ARTIFACTS[0].kind == kind)
        }
        if not hits:
            raise SystemExit(f"gen: nothing is called {target!r} (see `gen list`)")
        chosen |= hits
    return [gen for gen in GENERATORS if gen.__name__ in chosen]


def artifacts() -> list[Artifact]:
    return [artifact for gen in GENERATORS for artifact in gen.ARTIFACTS]


def _status(artifact: Artifact) -> str:
    if not artifact.preview.exists():
        return "no preview"
    if not artifact.official.exists():
        return "new"
    return "same" if _sha(artifact.preview) == _sha(artifact.official) else "changed"


def _snapshot(out_dir: Path) -> dict[Path, str]:
    """Every file below *out_dir* by content, to see what a render wrote.

    By content and not by modification time: a filesystem with one-second
    timestamps lets a file written right after the render started look older
    than it."""
    if not out_dir.exists():
        return {}
    return {p: _sha(p) for p in out_dir.rglob("*") if p.is_file()}


def render(gen: Generator) -> None:
    """Draw one generator, and hold it to exactly the files it declares.

    A preview left over from an earlier render must not pass for this one, so
    the generator's files go before it draws. A file it writes and does not
    declare would never be promoted or checked, so that fails too.
    """
    out_dir = preview_dir(gen.ARTIFACTS[0].kind)
    declared = {path for a in gen.ARTIFACTS for path in a.preview_files}
    for path in declared:
        path.unlink(missing_ok=True)
    print(f"── {short_name(gen)}")
    before = _snapshot(out_dir)
    gen.render(out_dir)
    missing = [a.name for a in gen.ARTIFACTS if not a.preview.exists()]
    if missing:
        raise SystemExit(f"gen: {short_name(gen)} did not write {', '.join(missing)}")
    after = _snapshot(out_dir)
    extra = sorted(
        str(path.relative_to(out_dir))
        for path, digest in after.items()
        if path not in declared and before.get(path) != digest
    )
    if extra:
        raise SystemExit(
            f"gen: {short_name(gen)} wrote files it does not declare: {', '.join(extra)}"
        )


# ── Commands ─────────────────────────────────────────────────────────────────


def cmd_list(_: argparse.Namespace) -> int:
    manifest = _read_json(MANIFEST)
    for gen in GENERATORS:
        print(short_name(gen))
        for artifact in gen.ARTIFACTS:
            entry = manifest.get(artifact.name)
            promoted = "promoted" if entry else "never promoted"
            print(f"  {artifact.name:45s} {promoted:15s} preview: {_status(artifact)}")
    return 0


def cmd_preview(args: argparse.Namespace) -> int:
    from fugue_thesis.gen.core.results import fingerprint
    from fugue_thesis.gen.core.tables import compile_previews

    rendered = _read_json(RENDERED)
    data = fingerprint()
    chosen = select(args.targets)
    for gen in chosen:
        render(gen)
        for artifact in gen.ARTIFACTS:
            rendered[artifact.name] = {"render": data, "sha256": _sha(artifact.preview)}
        # After each generator, so a later one failing does not leave these
        # previews redrawn and unrecorded.
        _write_json(RENDERED, rendered)
    compile_previews(preview_dir("table"))
    print()
    for gen in chosen:
        for artifact in gen.ARTIFACTS:
            print(f"  {_status(artifact):8s} {artifact.preview.relative_to(REPO_ROOT)}")
    return 0


def cmd_promote(args: argparse.Namespace) -> int:
    from fugue_thesis.gen.core.results import fingerprint

    rendered = _read_json(RENDERED)
    current = fingerprint()
    chosen = [a for gen in select(args.targets) for a in gen.ARTIFACTS]
    if not args.targets:
        chosen = [a for a in chosen if a.preview.exists()]
    # Everything is checked before anything is copied, so a refusal leaves
    # the official copies and the manifest as they were.
    for artifact in chosen:
        entry = rendered.get(artifact.name, {})
        if not artifact.preview.exists():
            raise SystemExit(f"gen: {artifact.name} has no preview. Run `gen preview`.")
        if entry.get("render") != current:
            raise SystemExit(
                f"gen: the preview of {artifact.name} was not drawn from the "
                f"current results and code. Run `gen preview` first."
            )
        if entry.get("sha256") != _sha(artifact.preview):
            raise SystemExit(
                f"gen: the preview of {artifact.name} changed after it was drawn."
            )
    # An artifact no generator writes any more has no official copy to keep in
    # step, so its entry goes rather than holding every later render back.
    registered = {a.name for a in artifacts()}
    after = {n: e for n, e in _read_json(MANIFEST).items() if n in registered}
    for artifact in chosen:
        after[artifact.name] = {"render": current}
    if len({entry["render"] for entry in after.values()}) > 1:
        stale = sorted(n for n, e in after.items() if e["render"] != current)
        raise SystemExit(
            "gen: the results or the generators changed since the official copies "
            "were promoted, and promoting only part of them would mix two renders. "
            "Preview and promote every one of them together: "
            "`gen preview && gen promote`.\n"
            f"  still from the old render: {', '.join(stale)}"
        )
    for artifact in chosen:
        artifact.official.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(artifact.preview, artifact.official)
        after[artifact.name] = {
            "render": current,
            "code": code_hash(),
            "sha256": _sha(artifact.official),
        }
        print(f"  promoted {artifact.official.relative_to(REPO_ROOT)}")
    _write_json(MANIFEST, after)
    return 0


_REFERENCE = re.compile(
    r"\\(?P<command>includegraphics|input)(?:\[[^]]*\])?\{(?P<path>[^}]+)\}"
)
#: A ``%`` that starts a comment: not escaped as ``\\%``.
_COMMENT = re.compile(r"(?<!\\)%.*")


def references() -> set[str]:
    """Every figure and generated table the document includes, as artifact names.

    Commented-out lines do not count: a figure dropped with ``%`` is a figure
    the document no longer shows. A figure may be named with or without its
    extension, as LaTeX accepts both.
    """
    found: set[str] = set()
    for tex in DOCUMENT_DIR.rglob("*.tex"):
        text = _COMMENT.sub("", tex.read_text(encoding="utf-8"))
        for match in _REFERENCE.finditer(text):
            path = Path(match["path"])
            if match["command"] == "includegraphics":
                found.add(str(path.with_suffix("")) if path.suffix else str(path))
            elif path.name.startswith("table_"):
                found.add(path.stem)
    return found


def problems() -> list[str]:
    """What is wrong with the official copies, without reading the results."""
    manifest = _read_json(MANIFEST)
    registered = artifacts()
    names = {a.name for a in registered}
    out: list[str] = []
    for artifact in registered:
        entry = manifest.get(artifact.name)
        if entry is None:
            out.append(f"{artifact.name}: never promoted")
        elif not artifact.official.exists():
            out.append(f"{artifact.name}: promoted but {artifact.official} is missing")
        elif _sha(artifact.official) != entry.get("sha256"):
            out.append(
                f"{artifact.name}: {artifact.official.relative_to(REPO_ROOT)} is not "
                f"the file that was promoted (edited by hand?)"
            )
    out += [
        f"{name}: in gen/promoted.json but no generator writes it"
        for name in manifest
        if name not in names
    ]
    if any(entry.get("code") != code_hash() for entry in manifest.values()):
        out.append(
            "the generators changed after the official copies were promoted: "
            "run `gen preview && gen promote`"
        )
    renders = {entry.get("render") for entry in manifest.values()}
    if len(renders) > 1:
        out.append(f"the official copies come from {len(renders)} different results")
    used = references()
    out += [
        f"{name}: generated but the document never includes it"
        for name in sorted(names - used)
    ]
    out += [
        f"{name}: the document includes it but no generator writes it"
        for name in sorted(used - names - HAND_MADE)
    ]
    return out


def cmd_check(_: argparse.Namespace) -> int:
    found = problems()
    for problem in found:
        print(f"  {problem}")
    if found:
        print(f"gen check: {len(found)} problem(s)")
        return 1
    print(f"gen check: {len(artifacts())} artifacts, all promoted from one render")
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="gen",
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="every artifact and its state").set_defaults(
        run=cmd_list
    )
    for name, run, help_ in (
        ("preview", cmd_preview, "draw into preview/"),
        ("promote", cmd_promote, "copy previews to their official paths"),
    ):
        p = sub.add_parser(name, help=help_)
        p.add_argument("targets", nargs="*", metavar="TARGET")
        p.set_defaults(run=run)
    sub.add_parser("check", help="verify the official copies").set_defaults(
        run=cmd_check
    )
    args = parser.parse_args(argv)
    code: int = args.run(args)
    return code


if __name__ == "__main__":
    sys.exit(main())
