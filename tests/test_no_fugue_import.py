"""The generators read fugue's results and never import fugue.

A script that imported ``helpers.paths`` from fugue through ``sys.path`` was
removed from this repository for tying the two together. What this repository
takes from fugue is files — the master CSVs, copied
into ``fugue_thesis/data/`` — and what the campaign fixed is written down in
``fugue_thesis/gen/campaign.py``.

So the guard is on both halves of that coupling: no module named ``fugue``, no
change to the import path, and no module loaded from inside a fugue checkout
under whatever name it was reached by. And a render reads its inputs from
``fugue_thesis/data/``, never from a fugue checkout.
"""

from __future__ import annotations

import ast
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _sources() -> list[Path]:
    return [
        p
        for folder in ("fugue_thesis/gen", "tests")
        for p in (ROOT / folder).rglob("*.py")
    ]


def _imported_names(path: Path) -> set[str]:
    names: set[str] = set()
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            names |= {alias.name for alias in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module:
            names.add(node.module)
    return names


def _touches_sys_path(path: Path) -> bool:
    """Whether the code reads or writes ``sys.path``, docstrings aside."""
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
        if (
            isinstance(node, ast.Attribute)
            and node.attr == "path"
            and isinstance(node.value, ast.Name)
            and node.value.id == "sys"
        ):
            return True
    return False


def test_no_source_file_imports_fugue() -> None:
    offenders = [
        str(path.relative_to(ROOT))
        for path in _sources()
        if any(n == "fugue" or n.startswith("fugue.") for n in _imported_names(path))
    ]
    assert offenders == []


def test_no_source_file_changes_the_import_path() -> None:
    """``sys.path`` plus ``import helpers.paths`` is how the old script did it."""
    offenders = [str(p.relative_to(ROOT)) for p in _sources() if _touches_sys_path(p)]
    assert offenders == []


#: Imports every module of ``gen`` and prints what ended up loaded, by name and
#: file.
_LOAD_PROBE = """
import importlib, json, pkgutil, sys
import fugue_thesis.gen as gen
for module in pkgutil.walk_packages(gen.__path__, prefix="fugue_thesis.gen."):
    importlib.import_module(module.name)
print(json.dumps({
    name: str(getattr(mod, "__file__", "") or "")
    for name, mod in list(sys.modules.items())
}))
"""


def test_loading_every_module_loads_nothing_from_fugue() -> None:
    """In a fresh interpreter: ``sys.modules`` here is shared with the other
    tests, and ``test_plugin_with_fugue`` loads fugue on purpose wherever it is
    installed. In this process the verdict would depend on the test order."""
    out = subprocess.run(
        [sys.executable, "-c", _LOAD_PROBE],
        capture_output=True,
        text=True,
        check=True,
        cwd=ROOT,
    )
    loaded: dict[str, str] = json.loads(out.stdout.splitlines()[-1])
    by_name = [n for n in loaded if n == "fugue" or n.startswith("fugue.")]
    from_checkout = [
        n for n, f in loaded.items() if "/fugue/src/" in f or "/fugue/helpers/" in f
    ]
    assert by_name == []
    assert from_checkout == []


def test_every_input_is_in_this_repository() -> None:
    from fugue_thesis.gen.core.results import inputs

    outside = [str(p) for p in inputs() if p.parent != ROOT / "fugue_thesis" / "data"]
    assert outside == []
