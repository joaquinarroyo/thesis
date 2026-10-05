"""The exponent b of each strategy's K^b law, in time, energy and memory.

The same fits the three law figures draw, so the table and the keys of those
figures cannot disagree.
"""

from pathlib import Path

from gen.artifacts import tables
from gen.campaign import parallel_slugs
from gen.core.plotter import EXECUTOR_LABELS
from gen.core.tables import _make_standalone, emit_table
from gen.core.tradeoffs import exponents

ARTIFACTS = tables("table_exponents")

_COLUMNS = (("time", "Tiempo"), ("energy", "Energía"), ("vram", "Memoria"))


def fragment() -> str:
    found = exponents()
    heads = " & ".join(rf"\textbf{{{head}}}" for _, head in _COLUMNS)
    lines = [
        r"\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}} l c c c @{}}",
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
    body = fragment()
    emit_table(
        out_dir,
        "table_exponents",
        body,
        _make_standalone(
            body,
            "Exponente del ajuste por estrategia.",
            "tab:exponentes",
            "160mm",
            "60mm",
        ),
    )
