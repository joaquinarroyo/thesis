"""How memory grows with the group size, as ``V ≈ s · K · V1``.

``V1`` is what one job holds alone and ``K · V1`` what the group would hold if
its jobs shared nothing, so ``s = V / (K · V1)`` is the share of a job each job
of the group holds: 1 when nothing is shared, less the more is. It needs no fit
and no split by model, and it reads every experiment of the main series.

``V1`` is the steady peak of the first job of the sequential run in the same
compile slice, averaged over passes. Uncompiled, every sequential job holds the
same, so the first is any of them. Compiled, it is the only one that ran with
nothing before: the later ones keep the memory of the CUDA graphs the earlier
ones captured, and their peak grows job after job.

Ray is read under FIFO, the scheduler that runs every trial to the end: a
pruned trial holds memory only while it lasts.

The memory is the steady peak (``VRAM_FIELD``): what each process held after
the first epoch, its CUDA context included, summed over concurrent processes.
"""

from __future__ import annotations

from functools import cache

import pandas as pd

from fugue_thesis.gen.campaign import baseline_slug, executor_slugs, pruning_schedulers
from fugue_thesis.gen.core.comparison import every_workload
from fugue_thesis.gen.core.plotter import EXECUTOR_LABELS
from fugue_thesis.gen.core.results import VRAM_FIELD
from fugue_thesis.gen.core.strings import pt


def _without_pruning(groups: pd.DataFrame) -> pd.DataFrame:
    return groups[~groups["scheduler"].isin(pruning_schedulers())]


@cache
def shares() -> pd.DataFrame:
    """One row per (executor, compiled, experiment): ``s``, ``K``, ``V`` and ``V1``."""
    data = every_workload()
    groups = _without_pruning(data.groups)
    base = baseline_slug()
    seq = groups[groups["executor"] == base]
    jobs = data.individual[data.individual["group_id"].isin(seq["group_id"])]
    # CSV order is run order: the first row of a group is the job that ran first.
    first = jobs.groupby("group_id", sort=False)[VRAM_FIELD].first()
    count = jobs.groupby("group_id", sort=False)[VRAM_FIELD].size()
    seq = seq.assign(v1=seq["group_id"].map(first), k=seq["group_id"].map(count))
    ref = seq.groupby(["exp_id", "compile"])[["v1", "k"]].mean()

    rows = []
    others = groups[groups["executor"] != base]
    means = others.groupby(["executor", "compile", "exp_id"])[VRAM_FIELD].mean()
    for (executor, compiled, exp_id), v in means.items():
        if (exp_id, compiled) not in ref.index or pd.isna(v):
            continue
        v1, k = ref.loc[(exp_id, compiled)]
        rows.append(
            {
                "executor": executor,
                "compile": bool(compiled),
                "exp_id": exp_id,
                "k": int(round(k)),
                "v": float(v),
                "v1": float(v1),
                "s": float(v) / (k * v1),
            }
        )
    return pd.DataFrame(rows)


def summary() -> dict[tuple[str, bool], tuple[float, float, float]]:
    """``{(executor, compiled): (median, min, max)}`` of ``s`` over the experiments."""
    df = shares()
    out = {}
    for (executor, compiled), d in df.groupby(["executor", "compile"]):
        out[(executor, bool(compiled))] = (
            float(d["s"].median()),
            float(d["s"].min()),
            float(d["s"].max()),
        )
    return out


def table_fragment() -> str:
    """``s`` per strategy: median and range uncompiled, median compiled."""
    stats = summary()
    base = baseline_slug()
    out = [
        r"\begingroup",
        r"\small",
        r"\renewcommand{\arraystretch}{1.2}",
        r"\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}} l c c c @{}}",
        r"\toprule",
        r"\textbf{Estrategia} & \multicolumn{2}{c}{\textbf{Sin compilar}}"
        r" & \textbf{Compilado} \\",
        r" & Mediana & Rango & Mediana \\",
        r"\midrule",
    ]
    for executor in executor_slugs():
        if executor == base or (executor, False) not in stats:
            continue
        med, lo, hi = stats[(executor, False)]
        comp = stats.get((executor, True))
        compiled = f"{comp[0]:.2f}" if comp else "--"
        name = EXECUTOR_LABELS.get(executor, executor)
        out.append(rf"{name} & {med:.2f} & {lo:.2f}--{hi:.2f} & {compiled} \\")
    out += [
        r"\bottomrule",
        r"\end{tabular*}",
        "",
        r"\vspace{6pt}",
        r"\noindent{\scriptsize",
        pt("memory_law_note"),
        "}",
        r"\endgroup",
    ]
    return "\n".join(out) + "\n"
