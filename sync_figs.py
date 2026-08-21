#!/usr/bin/env python3
"""Copy a generated figure set into the thesis, wholesale.

WHY THIS EXISTS. ``figs/gen_all_plots.py`` writes to a timestamped directory;
the document reads images from ``thesis/src/img/figs`` and ``\\input``s the
generated tables from ``thesis/src/src``. Until this script the bridge was
manual copying, which is how the thesis ended up carrying figures generated
before the data fixes of August 2026 while the text already quoted the
corrected numbers.

Everything in the set is copied, preserving the subdirectory layout, rather
than a curated list: a mapping has to be kept in step with the generator, and
a new figure missing from it would silently never reach the document. Images
keep their generated path, so ``base_nocompile/speedup.png`` is included as
``img/figs/base_nocompile/speedup.png``.

Run it after ``fugue plots``; with no argument it takes the
newest set under ``figs/``.

Los renders no se versionan (ver `.gitignore`): son derivados de los CSV
maestros. El flujo es regenerar y sincronizar — lo que queda en git son las
copias bajo ``thesis/src/img/``, que es lo que compila la tesis.

Usage:
    fugue plots                                  # genera un render nuevo
    python thesis/sync_figs.py           # sincroniza el más reciente
    python thesis/sync_figs.py figs/<timestamp> --dry-run
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

# Run as `python thesis/sync_figs.py`, sys.path[0] is thesis/ — so the repo it
# lives in is not importable without this.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from helpers import paths  # noqa: E402

IMG_DEST = Path("thesis/src/img/figs")
TEX_DEST = Path("thesis/src/src")


def newest_set() -> Path:
    """The most recent render, wherever the generators were told to write.

    ``paths.figs_dir()`` rather than a literal ``figs/``: it is absolute and
    honours ``$FUGUE_FIGS_DIR``, so this finds the renders that were actually
    produced instead of whatever happens to sit under the current directory.
    Sorted by name because the subdirectories are timestamps.
    """
    root = paths.figs_dir()
    dirs = sorted(p for p in root.glob("*") if p.is_dir() and p.name[0].isdigit())
    if not dirs:
        raise SystemExit(f"no generated figure set under {root}")
    return dirs[-1]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source", nargs="?", help="generated set (default: newest)")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    src = Path(args.source) if args.source else newest_set()
    if not src.is_dir():
        raise SystemExit(f"{src} is not a directory")
    print(f"from {src}\n")
    dry = "(dry) " if args.dry_run else ""

    # Images: wipe first, so a figure dropped from the generator also
    # disappears from the thesis instead of lingering as a stale include.
    if IMG_DEST.exists() and not args.dry_run:
        shutil.rmtree(IMG_DEST)
    imgs = sorted(src.rglob("*.png"))
    for path in imgs:
        rel = path.relative_to(src)
        dst = IMG_DEST / rel
        if not args.dry_run:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, dst)
        print(f"  {dry}img  {rel}")

    # Generated tables are \input from src/, next to the hand-written chapters.
    tables = sorted(src.glob("table_*.tex"))
    for path in tables:
        if not args.dry_run:
            shutil.copy2(path, TEX_DEST / path.name)
        print(f"  {dry}tex  {path.name}")

    print(f"\nimages: {len(imgs)} | tables: {len(tables)}")
    if args.dry_run:
        print("(dry-run: nothing written)")
        return 0

    # The document has to reference what was copied; anything it includes and
    # the set does not provide would only fail at compile time.
    included = set()
    for tex in TEX_DEST.glob("*.tex"):
        for line in tex.read_text().splitlines():
            if "includegraphics" in line and "img/figs/" in line:
                included.add(line.split("img/figs/")[1].split("}")[0])
    present = {str(p.relative_to(src)) for p in imgs}
    missing = sorted(included - present)
    unused = sorted(present - included)
    if missing:
        print(f"BROKEN REFERENCES: {', '.join(missing)}")
    print(f"generated and unreferenced: {len(unused)}")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
