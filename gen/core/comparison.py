"""The executors over the campaign's runs: bar figures, scatters and tables.

Three slices of the same results, which differ in which workloads they hold
and in nothing else about how a run is read:

- every workload, drawn a workload type at a time, for the bar figures, the
  scatters and the summary tables;
- the unscheduled workloads, for the per-experiment tables of ensembles and
  cross-validation;
- the scheduled one, for the HPO table, which keeps every scheduler apart.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Any, Literal

import numpy as np
import pandas as pd

from gen.campaign import (
    MAIN_GPU,
    executor_slugs,
    scheduled_modes,
    unscheduled_modes,
    workload_slugs,
)
from gen.core.plotter import (
    BASELINE,
    EXECUTOR_COLORS,
    EXECUTOR_LABELS,
    METRICS,
    MetricInput,
    _best_scheduler,
    add_series_key,
    crossed_keys,
    experiments_for_modes,
    extract_gpu_name,
    filter_by_gpu,
    keep_fullest_features,
    make_series_palette,
    metric_plot,
    plot_energy_vs_vram,
    plot_scatter_util_vs_time,
    shades_of,
    slice_by_compile,
)
from gen.core.results import results
from gen.core.tables import (
    BASE_PARALLEL,
    HPO_SERIES,
    HPO_SERIES_EXECUTOR,
    emit_table,
    gen_base_merged_tex,
    gen_hpo_merged_tex,
    load_base,
    load_hpo,
    load_registry,
)


@dataclass(frozen=True)
class Slice:
    """The runs of some workloads, on the main card, at their fullest features."""

    groups: pd.DataFrame
    individual: pd.DataFrame
    #: The experiments of those workloads, in the order the figures draw them.
    experiments: list[str]


@cache
def _slice(modes: tuple[str, ...]) -> Slice:
    raw = results()
    # Before anything is drawn or tabulated, so every output reads the one
    # configuration the comparison is about rather than the mean of every rung
    # the ablation left in the results.
    groups, kept = keep_fullest_features(
        filter_by_gpu(raw.groups, MAIN_GPU), raw.individual
    )
    individual = raw.individual if kept is None else kept
    return Slice(groups, individual, experiments_for_modes(raw.groups, modes))


def every_workload() -> Slice:
    return _slice(tuple(workload_slugs()))


#: What tells the two halves of the factor apart on a bar figure, and the
#: column the series key is built from. Prose rather than the raw ``True`` /
#: ``False``: the key is read by somebody who has not seen the CSV.
CONFIGURATION = "configuration"


def _configurations(gdf: pd.DataFrame) -> pd.DataFrame:
    """Name each row's compile configuration in the figure's own language."""
    from gen.core.strings import pt

    out = gdf.copy()
    out[CONFIGURATION] = np.where(out["compile"], pt("compile_on"), pt("compile_off"))
    return out


def _series(
    gdf: pd.DataFrame, executors: list[str]
) -> tuple[list[str], dict[str, str], str]:
    """The keys in reading order, their colours, and which one is the reference.

    The factor's two levels come out un-compiled first: that one is the
    reference the whole figure is divided by, and a key that lists the
    treatment before the control reads backwards. The shades follow from that
    order, so the reference is the solid one and the treatment the pale one.
    """
    from gen.core.strings import pt

    present = set(gdf["series_key"].dropna())
    keys = [
        key
        for slug in executors
        for value in (pt("compile_off"), pt("compile_on"))
        if (key := f"{EXECUTOR_LABELS.get(slug, slug)} ({value})") in present
    ]
    reference = f"{EXECUTOR_LABELS.get(BASELINE, BASELINE)} ({pt('compile_off')})"
    return keys, make_series_palette(keys, ["executor", CONFIGURATION]), reference


def _key(gdf: pd.DataFrame, executors: list[str]) -> list[Any]:
    """The two factors named separately, which is what fits above the figure."""
    from gen.core.strings import pt

    drawn = set(gdf["executor"])
    strategies = [
        (EXECUTOR_LABELS.get(slug, slug), EXECUTOR_COLORS.get(slug, "#999999"))
        for slug in executors
        if slug in drawn
    ]
    # The same two lightnesses every strategy's pair is drawn in, with the hue
    # taken out: what the swatches stand for is the shade, not a colour.
    dark, pale = shades_of("#8a8a8a", 2)
    return crossed_keys(
        strategies, [(pt("compile_off"), dark), (pt("compile_on"), pale)]
    )


def workload_bars(out_dir: Path, metric: str, workloads: Sequence[str]) -> None:
    """One bar figure per workload type, both compile configurations inside it.

    Ray is one series, on the scheduler that ran each experiment fastest:
    chosen on the runs that did not compile and kept for both, so the two bars
    of a pair differ in the factor alone. Four schedulers times two
    configurations is fourteen entries in a key above a 3.3 in figure; the HPO
    table still reports every one of them.
    """
    data = every_workload()
    executors = executor_slugs()
    gdf = data.groups[
        data.groups["exp_id"].isin(data.experiments)
        & data.groups["executor"].isin(executors)
    ]
    gdf = _best_scheduler(gdf, chosen_from=gdf[~gdf["compile"]])
    gdf = add_series_key(_configurations(gdf), ["executor", CONFIGURATION])
    idf = data.individual[data.individual["executor"].isin(executors)]
    idf = idf.merge(
        gdf[["group_id", "series_key"]].drop_duplicates(), on="group_id", how="left"
    )
    series_keys, series_colors, reference_key = _series(gdf, executors)

    # Every multiple on the figure is taken against the runs that did not
    # compile, the baseline's own included. Matched by configuration instead,
    # both baseline bars are 1 by construction and the factor is the one thing
    # the reference cannot show.
    mi = MetricInput(
        groups=gdf,
        individual=idf,
        executors=executors,
        reference=gdf[~gdf["compile"]],
        reference_key=reference_key,
    )
    out = out_dir / "workload"
    out.mkdir(parents=True, exist_ok=True)
    for mode in workloads:
        metric_plot(
            METRICS[metric],
            mi,
            [e for e in experiments_for_modes(gdf, (mode,)) if e in data.experiments],
            series_keys,
            series_colors,
            out,
            gpu_name=extract_gpu_name(gdf),
            keys=_key(gdf, executors),
            suffix=f"_{mode}",
        )


def workload_scatter(
    out_dir: Path, which: Literal["util_vs_time", "energy_vs_vram"]
) -> None:
    """A scatter over every un-compiled run.

    The two are read for opposite things. The utilisation one is read point by
    point — whether occupancy bought time, which turns on the size class — so
    it is cut into one panel per class. The energy/VRAM one is read as one
    cloud, for how wide a band each strategy occupies, and panels would break
    the band it exists to show.
    """
    data = every_workload()
    executors = executor_slugs()
    gdf, idf = slice_by_compile(data.groups, data.individual, data.experiments, False)
    gdf = gdf[gdf["executor"].isin(executors)]
    idf = idf[idf["executor"].isin(executors)]
    out = out_dir / "workload_nocompile"
    out.mkdir(parents=True, exist_ok=True)
    present = [e for e in data.experiments if e in gdf["exp_id"].unique()]
    draw = plot_scatter_util_vs_time if which == "util_vs_time" else plot_energy_vs_vram
    draw(
        gdf,
        idf,
        present,
        executors,
        out,
        gpu_name=extract_gpu_name(gdf),
        facet=which == "util_vs_time",
    )


def base_tables(out_dir: Path) -> None:
    """One merged table per unscheduled workload type, both configurations in it.

    Eleven experiments of eight rows each runs onto a second page and is
    cramped on both, and the axis to cut along is the one the chapter groups on.
    """
    data = _slice(unscheduled_modes())
    agg = load_base(data.groups, data.individual)
    parallel = [(k, n) for k, n in BASE_PARALLEL if k in executor_slugs()]
    reg = load_registry()
    gpu_name = extract_gpu_name(data.groups)
    types = [
        w
        for w in workload_slugs()
        if any(reg.get(e, {}).get("type") == w for e in agg["exp_id"].unique())
    ]
    for w in types:
        emit_table(
            out_dir,
            f"table_base_{w}",
            gen_base_merged_tex(
                agg, reg, parallel=parallel, gpu_name=gpu_name, workload=w
            ),
            gen_base_merged_tex(
                agg,
                reg,
                parallel=parallel,
                out_format="pdf",
                gpu_name=gpu_name,
                workload=w,
            ),
        )


def hpo_table(out_dir: Path) -> None:
    """The sweeps, with every scheduler as its own row."""
    data = _slice(scheduled_modes())
    agg = load_hpo(data.groups, data.individual)
    series = [
        (k, n)
        for k, n in HPO_SERIES
        if HPO_SERIES_EXECUTOR.get(k, k) in executor_slugs()
    ]
    reg = load_registry()
    gpu_name = extract_gpu_name(data.groups)
    emit_table(
        out_dir,
        "table_hpo",
        gen_hpo_merged_tex(agg, reg, hpo_series=series, gpu_name=gpu_name),
        gen_hpo_merged_tex(
            agg, reg, hpo_series=series, out_format="pdf", gpu_name=gpu_name
        ),
    )
