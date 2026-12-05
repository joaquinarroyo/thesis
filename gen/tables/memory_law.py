"""The megabytes one more model adds (b) and the base (a), per strategy and model."""

from pathlib import Path

from gen.artifacts import tables

ARTIFACTS = tables("table_memory_law")


def render(out_dir: Path) -> None:
    from gen.core.memory_law import table_fragment
    from gen.core.tables import Standalone, emit_table

    emit_table(
        out_dir,
        "table_memory_law",
        table_fragment(),
        Standalone(
            "Ley de memoria a + b K por estrategia y modelo.",
            "tab:ley-memoria",
            "160mm",
            "70mm",
        ),
    )
