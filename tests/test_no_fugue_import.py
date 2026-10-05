"""The generators read fugue's results and never import fugue.

A script that imported ``helpers.paths`` from fugue through ``sys.path`` was
removed from this repository for tying the two together. What this repository
takes from fugue is files — the master CSVs and ``ram_profiles.json`` — and
what the campaign fixed is written down in ``gen/campaign.py``.
"""

from __future__ import annotations

import ast
import importlib
import sys
from pathlib import Path

from gen.registry import GENERATORS

ROOT = Path(__file__).resolve().parent.parent


def _imported_names(path: Path) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            names |= {alias.name for alias in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module:
            names.add(node.module)
    return names


def test_no_source_file_imports_fugue() -> None:
    offenders = [
        str(path.relative_to(ROOT))
        for folder in ("gen", "tests")
        for path in (ROOT / folder).rglob("*.py")
        if any(n == "fugue" or n.startswith("fugue.") for n in _imported_names(path))
    ]
    assert offenders == []


def test_loading_every_generator_leaves_fugue_unloaded() -> None:
    for gen in GENERATORS:
        importlib.import_module(gen.__name__)
    loaded = [m for m in sys.modules if m == "fugue" or m.startswith("fugue.")]
    assert loaded == []
