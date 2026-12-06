"""The exponent b of each strategy's K^b law, in time and energy.

Memory has its own law, V ≈ s·K·V1, and its own table (:mod:`gen.tables.memory_law`).

The same fits the three law figures draw, so the table and the keys of those
figures cannot disagree.
"""

from pathlib import Path

from gen.artifacts import tables
from gen.campaign import parallel_slugs

ARTIFACTS = tables("table_exponents")

_COLUMNS = (("time", "Tiempo"), ("energy", "Energía"))


def fragment() -> str:
    from gen.core.plotter import EXECUTOR_LABELS
    from gen.core.tradeoffs import exponents

    found = exponents()
    heads = " & ".join(rf"\textbf{{{head}}}" for _, head in _COLUMNS)
    lines = [
        r"\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}} l c c @{}}",
        r"\toprule",
        rf"& {heads} \\",
        r"\midrule",
    ]
    for slug in parallel_slugs():
        cells = " & ".join(f"$K^{{{found[dim][slug]:.2f}}}$" for dim, _ in _COLUMNS)
        lines.append(rf"{EXECUTOR_LABELS[slug]} & {cells} \\")
    lines += [r"\bottomrule", r"\end{tabular*}"]
    return "\n".join(lines) + "\n"


def render(out_dir: Path) -> None:
    from gen.core.tables import Standalone, emit_table

    body = fragment()
    emit_table(
        out_dir,
        "table_exponents",
        body,
        Standalone(
            "Exponente del ajuste por estrategia.",
            "tab:exponentes",
            "160mm",
            "60mm",
        ),
    )
