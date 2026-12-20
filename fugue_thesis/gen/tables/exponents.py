"""One row per strategy with the fitted parameter of each of the chapter's laws.

Time and energy follow ``K^b``; memory follows ``V ≈ s·K·V1`` and is summarised
by the median ``s`` uncompiled; the compile effect follows ``c = a·T^b`` and is
summarised by its exponent and the length where it crosses 1. Every number is
taken from the same fits the law figures and the memory table draw, so the
synthesis table cannot disagree with them.
"""

from pathlib import Path

from fugue_thesis.gen.artifacts import tables

ARTIFACTS = tables("table_exponents")


def fragment() -> str:
    from fugue_thesis.gen.campaign import baseline_slug, executor_slugs
    from fugue_thesis.gen.core import memory_law
    from fugue_thesis.gen.core.interaction import compile_effect, crossed, fits
    from fugue_thesis.gen.core.plotter import EXECUTOR_LABELS
    from fugue_thesis.gen.core.results import main_runs
    from fugue_thesis.gen.core.tradeoffs import exponents

    found = exponents()
    memory = memory_law.summary()
    groups = main_runs().groups
    effect = compile_effect(
        groups[groups["exp_id"].isin(crossed(groups))], executor_slugs()
    )
    compiled = {fit.executor: fit for fit in fits(effect)}

    lines = [
        r"\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}} l c c c c @{}}",
        r"\toprule",
        r"& \textbf{Tiempo} & \textbf{Energía} & \textbf{Memoria}"
        r" & \textbf{Compilación} \\",
        r"& $K^{b}$ & $K^{b}$ & $s$ & $T^{b}$ (equilibrio) \\",
        r"\midrule",
    ]
    for slug in executor_slugs():
        is_base = slug == baseline_slug()
        time = "--" if is_base else f"$K^{{{found['time'][slug]:.2f}}}$"
        energy = "--" if is_base else f"$K^{{{found['energy'][slug]:.2f}}}$"
        share = memory.get((slug, False))
        mem = "--" if is_base or share is None else f"{share[0]:.2f}"
        fit = compiled.get(slug)
        comp = (
            "--"
            if fit is None
            else rf"$T^{{{fit.slope:.2f}}}$ ($\approx {fit.breakeven:.0f}$\,s)"
        )
        lines.append(
            rf"{EXECUTOR_LABELS[slug]} & {time} & {energy} & {mem} & {comp} \\"
        )
    lines += [r"\bottomrule", r"\end{tabular*}"]
    return "\n".join(lines) + "\n"


def render(out_dir: Path) -> None:
    from fugue_thesis.gen.core.tables import Standalone, emit_table

    emit_table(
        out_dir,
        "table_exponents",
        fragment(),
        Standalone(
            "Parámetro del ajuste de cada ley, por estrategia.",
            "tab:exponentes",
            "180mm",
            "60mm",
        ),
    )
