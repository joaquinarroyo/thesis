"""In how many runs of each strategy the group beat each fraction of the baseline.

A run is one experiment of E01–E15 in one compile configuration: thirty per
strategy. The group time is the mean over the repetitions, and every run, the
compiled ones included, is divided by the sequential baseline that did *not*
compile — the fixed reference the bar figures and the summary tables use. Ray
enters on its fastest scheduler, chosen on the un-compiled runs and kept for
both configurations, as in the bar figures.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import pandas as pd

from gen.artifacts import tables
from gen.campaign import baseline_slug, parallel_slugs

ARTIFACTS = tables("table_thresholds")

#: The fractions of the baseline's time the rows count runs under.
THRESHOLDS = (0.90, 0.75, 0.50)


def ratios() -> pd.DataFrame:
    """One row per (experiment, strategy, configuration): group time over baseline."""
    from gen.core.comparison import every_workload
    from gen.core.plotter import best_scheduler

    data = every_workload()
    groups = data.groups[data.groups["mode"] != "multi_model"]
    groups = best_scheduler(groups, chosen_from=groups[~groups["compile"]])
    means = (
        groups.groupby(["exp_id", "executor", "compile"])["T_group"]
        .mean()
        .reset_index()
    )
    base = means[(means["executor"] == baseline_slug()) & ~means["compile"]]
    parallel = means[means["executor"].isin(parallel_slugs())].copy()
    parallel["ratio"] = parallel["T_group"] / parallel["exp_id"].map(
        base.set_index("exp_id")["T_group"]
    )
    return parallel


def counts() -> dict[float, dict[str, int]]:
    runs = ratios()
    return {
        th: {
            slug: int(((runs["executor"] == slug) & (runs["ratio"] <= th)).sum())
            for slug in parallel_slugs()
        }
        for th in THRESHOLDS
    }


def fragment() -> str:
    from gen.core.plotter import EXECUTOR_LABELS

    found = counts()
    heads = " & ".join(rf"\textbf{{{EXECUTOR_LABELS[s]}}}" for s in parallel_slugs())
    lines = [
        r"\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}} l rrr @{}}",
        r"\toprule",
        rf"\textbf{{Tiempo del grupo}} & {heads} \\",
        r"\midrule",
    ]
    for i, th in enumerate(THRESHOLDS):
        label = rf"$\le {round(th * 100)}$\,\%"
        if i == 0:
            label += r" del \emph{baseline}"
        cells = " & ".join(f"{found[th][s]:2d}" for s in parallel_slugs())
        lines.append(rf"{label} & {cells} \\")
    lines += [r"\bottomrule", r"\end{tabular*}"]
    return "\n".join(lines) + "\n"


def render(out_dir: Path) -> None:
    from gen.core.tables import Standalone, emit_table

    body = fragment()
    emit_table(
        out_dir,
        "table_thresholds",
        body,
        Standalone(
            "Corridas bajo cada fracción del baseline.",
            "tab:umbrales",
            "160mm",
            "60mm",
        ),
    )
