"""In how many runs of each strategy the group beat each fraction of the baseline.

A run is one experiment of E01–E15 in one compile configuration: thirty per
strategy. The group time is the mean over the repetitions, and it is divided by
the sequential baseline's mean *in the same configuration*. Ray enters on the
scheduler that was fastest in that experiment and configuration.
"""

from pathlib import Path

import pandas as pd

from gen.artifacts import tables
from gen.campaign import baseline_slug, parallel_slugs
from gen.core.comparison import every_workload
from gen.core.plotter import EXECUTOR_LABELS
from gen.core.tables import _make_standalone, emit_table

ARTIFACTS = tables("table_thresholds")

#: The fractions of the baseline's time the rows count runs under.
THRESHOLDS = (0.90, 0.75, 0.50)


def ratios() -> pd.DataFrame:
    """One row per (experiment, strategy, configuration): group time over baseline."""
    data = every_workload()
    groups = data.groups[data.groups["mode"] != "multi_model"]
    means = (
        groups.groupby(["exp_id", "executor", "scheduler", "compile"], dropna=False)[
            "T_group"
        ]
        .mean()
        .reset_index()
    )
    base = means[means["executor"] == baseline_slug()].set_index(["exp_id", "compile"])[
        "T_group"
    ]
    parallel = means[means["executor"].isin(parallel_slugs())]
    # The fastest scheduler of each cell; every other executor has one row.
    best = (
        parallel.sort_values("T_group")
        .groupby(["exp_id", "executor", "compile"])
        .head(1)
        .copy()
    )
    best["ratio"] = [
        t / base[(e, c)]
        for t, e, c in zip(best["T_group"], best["exp_id"], best["compile"])
    ]
    return best


def counts() -> dict[float, dict[str, int]]:
    best = ratios()
    return {
        th: {
            slug: int(((best["executor"] == slug) & (best["ratio"] <= th)).sum())
            for slug in parallel_slugs()
        }
        for th in THRESHOLDS
    }


def fragment() -> str:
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
    body = fragment()
    emit_table(
        out_dir,
        "table_thresholds",
        body,
        _make_standalone(
            body,
            "Corridas bajo cada fracción del baseline.",
            "tab:umbrales",
            "160mm",
            "60mm",
        ),
    )
