"""The share of a job each job of the group holds (s), per strategy."""

from pathlib import Path

from fugue_thesis.gen.artifacts import tables

ARTIFACTS = tables("table_memory_law")


def render(out_dir: Path) -> None:
    from fugue_thesis.gen.core.memory_law import table_fragment
    from fugue_thesis.gen.core.tables import Standalone, emit_table

    emit_table(
        out_dir,
        "table_memory_law",
        table_fragment(),
        Standalone(
            "Ley de memoria V = s K V1 por estrategia.",
            "tab:ley-memoria",
            "160mm",
            "70mm",
        ),
    )
