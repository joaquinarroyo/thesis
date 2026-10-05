"""
Generate LaTeX comparison tables from master_groups.csv.

Two merged tables (one row per executor, sin/con torch.compile side by side):
  table_base.{tex,pdf}  — Seq + parallel, ensemble+CV (E01–E11)
  table_hpo.{tex,pdf}   — Seq + MPS + Ray schedulers + Modelo Unificado, HPO (E12–E15)

Extension points (module-level constants):
  BASE_PARALLEL      — add ("unified_model", "Modelo Unificado") to include it in base tables
  HPO_SERIES         — append ("executor_key", "Display") to add HPO rows

Usage:
    fugue tables
    fugue tables --table base
    fugue tables --table hpo
"""

from __future__ import annotations

import math
import re
import shutil
import subprocess
from collections.abc import Mapping
from functools import lru_cache
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from gen.campaign import (
    baseline_slug,
    executor_specs,
    get_executor,
    parallel_slugs,
    unscheduled_modes,
)
from gen.core.plotter import (
    EXECUTOR_LABELS,
)
from gen.core.sizes import (
    model_dataset_pairs,
)
from gen.core.strings import tt


def _baseline_row() -> tuple[str, str]:
    """The reference row every table opens with."""
    slug = baseline_slug()
    return slug, EXECUTOR_LABELS.get(slug, slug)


# ── Experiment ordering ───────────────────────────────────────────────────────

# Rows are grouped by the experiment's own ``size`` field, in this order, and
# sorted by id inside each group. This used to be three literal lists of ids
# plus a fourth for HPO — a claim about one registry: an experiment somebody
# adds is silently missing from the table, and one that is removed leaves a
# KeyError behind.
SIZE_ORDER = ("small", "medium", "large", "mixed")


def group_by_workload(reg: dict[str, Any], exps: list[str]) -> dict[str, list[str]]:
    """``{workload type: [exp_id, ...]}``, in the order the workloads register.

    The axis the tables group by, matching the one the figures are cut along.
    They used to group by size class, which was the axis of a chapter section
    that no longer exists: with the analysis organised by what the workload
    lets a group share, a size heading in the middle of a table is a second
    organising idea that nothing downstream uses. The size itself stays, as a
    column — it is a property of the experiment, and losing it would cost the
    reader something the grouping never gave them anyway.
    """
    from gen.campaign import workload_slugs

    grouped: dict[str, list[str]] = {}
    for exp_id in sorted(exps):
        grouped.setdefault(reg.get(exp_id, {}).get("type") or "other", []).append(
            exp_id
        )
    order = [w for w in workload_slugs() if w in grouped]
    order += sorted(set(grouped) - set(order))
    return {w: grouped[w] for w in order}


# ── Display name maps ─────────────────────────────────────────────────────────

MODEL_NAMES = {
    "mlp": "MLP",
    "simplecnn": "SimpleCNN",
    "mobilenet_v3_small": "MobileNetV3-S",
    "resnet18": "ResNet-18",
    "resnet50": "ResNet-50",
    "lenet": "LeNet",
    "transformer": "Transformer",
    "xlm_roberta": "XLM-R",
    "vgg16_cbam": "VGG16-CBAM",
}
DATASET_NAMES = {
    "cal_housing": r"Cal.\ Housing",
    "cifar10": "CIFAR-10",
    "cifar100": "CIFAR-100",
    "mnist": "MNIST",
    "wikitext": "WikiText",
    "sst2": "SST-2",
    "imagenette": "Imagenette",
}
TYPE_NAMES = {
    "ensemble": "Ens.",
    "cv": "CV",
    "hpo": "HPO",
    "multi_model": "Multi",
}

_TEX_SPECIALS = re.compile(r"([_&%#$])")


def _tex(raw: str) -> str:
    """Escape a registry value so LaTeX survives it.

    Every display map above falls back to the raw registry string, and a slug
    like ``multi_model`` carries an underscore. Outside math mode that is not a
    cosmetic problem: it fails the build.
    """
    return _TEX_SPECIALS.sub(r"\\\1", raw)


def exp_cells(cfg: dict[str, Any]) -> tuple[str, str, str]:
    """The model / dataset / type columns for one experiment.

    An experiment training several pairs has no single model or dataset to
    name, so it names its shape instead of leaving two columns blank. One
    that trains a single pair is named after that pair, however its workload
    happens to store it.
    """
    pairs = model_dataset_pairs(cfg)
    tipo = cfg.get("type", "")
    tipo_cell = TYPE_NAMES.get(tipo, _tex(tipo))
    if len(pairs) != 1:
        return tt("multi_model"), tt("multi_dataset"), tipo_cell
    model, dataset = (str(v or "") for v in pairs[0])
    return (
        MODEL_NAMES.get(model, _tex(model)),
        DATASET_NAMES.get(dataset, _tex(dataset)),
        tipo_cell,
    )


#: Size class as a table cell, which is where it goes now that it no longer
#: groups the rows. Abbreviated to the width of the column it replaces.
SIZE_CELLS = {"small": "Peq.", "medium": "Med.", "large": "Gr.", "mixed": "Mix."}


# ── Executor extension points ─────────────────────────────────────────────────

# One row per parallel executor, in registry order.
BASE_PARALLEL: list[tuple[str, str]] = [
    (spec.slug, spec.label) for spec in executor_specs() if not spec.baseline
]


# An executor that schedules trials contributes one series per scheduler; every
# other parallel executor contributes one. The series key doubles as an i18n
# lookup (``series_<key>``), so it is the slug: a translation table keyed by
# anything else needs a map from slugs to that spelling, and the one entry it
# had ("mp" → "mps") was a legend string written before the slug existed.


def _build_hpo_series() -> tuple[list[tuple[str, str]], dict[str, str], set[str]]:
    series: list[tuple[str, str]] = []
    owner: dict[str, str] = {}
    scheduled: set[str] = set()
    for spec in executor_specs():
        if spec.baseline:
            continue
        if spec.supports_scheduler:
            for key, label in spec.options.get("scheduler", {}).items():
                series.append((key, label))
                owner[key] = spec.slug
                scheduled.add(key)
        else:
            series.append((spec.slug, spec.label))
            owner[spec.slug] = spec.slug
    return series, owner, scheduled


# HPO_SERIES: the rows of the HPO table. HPO_SERIES_EXECUTOR maps each series
# key (as stored in agg_hpo["series"]) back to the executor it came from, so
# gen_all_plots can drop rows when --executors restricts the active set.
HPO_SERIES, HPO_SERIES_EXECUTOR, _SCHEDULER_SERIES = _build_hpo_series()


def _hpo_row_label(key: str, display: str) -> str:
    """Display name for one HPO series row (e.g. ``Ray (FIFO)``, ``MPS``).

    Only a scheduler row names its executor: a row that *is* an executor is
    already named by its label, and "MPS (MPS)" is what testing ``owner !=
    key`` produced back when a series key could differ from its slug.
    """
    if key in _SCHEDULER_SERIES:
        owner = HPO_SERIES_EXECUTOR.get(key, key)
        return f"{EXECUTOR_LABELS.get(owner, owner)} ({display})"
    # Not *display*: that is the registry label, captured at import and
    # therefore always English. The row is an executor, so its slug is the key
    # and the translation is one lookup away — and the table of a thesis in
    # Spanish was printing "Unified Model" in the column that every other row
    # had translated.
    return EXECUTOR_LABELS.get(key, display)


# ── LaTeX preamble (standalone PDF mode) ──────────────────────────────────────

_PREAMBLE = r"""\documentclass[11pt]{article}
\usepackage[paperwidth={width}, paperheight={height}, top=0.3cm, bottom=0.3cm, left=1.5cm, right=1.5cm]{geometry}
\usepackage[active, tightpage]{preview}
\PreviewBorder=20pt
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage[{babel_lang}]{babel}
\usepackage{booktabs}
\usepackage{multirow}
\usepackage{array}
\usepackage{tabularx}
\usepackage{caption}
\usepackage{amsmath}
\usepackage{makecell}
\usepackage[table]{xcolor}
\usepackage[export]{adjustbox}
\usepackage{tikz}

% The range that follows a median in the integral table. The document defines
% its own; this is here so the standalone preview of that table compiles too.
\providecommand{\rg}[2]{{\scriptsize[#1--#2]}}
\providecommand{\sd}[1]{{\scriptsize$\pm$#1}}
% \checkmark comes from amssymb; the document gets it from newtxmath.
\usepackage{amssymb}

% Tree connector macros — small TikZ snippets that stack vertically across
% adjacent tabular rows to form a directory-style tree. Each macro renders a
% fixed-size box whose origin sits on the text baseline, so the right-side
% label aligns naturally with the row content.
%   \tcorner : └─   (last child of its parent)
%   \ttee    : ├─   (non-last child)
%   \tvbar   : │    (vertical pass-through; extends an ancestor's line)
\newcommand{\tboxh}{0.4em}
\newcommand{\tboxv}{0.55em}
\newcommand{\tcorner}{%
  \tikz[baseline=0.1ex]{
    \draw[line width=0.4pt] (0,1ex+\tboxv) -- (0,0.4ex) -- (\tboxh,0.4ex);
  }\hspace{0.15em}%
}
\newcommand{\ttee}{%
  \tikz[baseline=0.1ex]{
    \draw[line width=0.4pt] (0,1ex+\tboxv) -- (0,-\tboxv);
    \draw[line width=0.4pt] (0,0.4ex) -- (\tboxh,0.4ex);
  }\hspace{0.15em}%
}
\newcommand{\tvbar}{%
  \tikz[baseline=0.1ex]{
    \draw[line width=0.4pt] (0,1ex+\tboxv) -- (0,-\tboxv);
  }\hspace{0.15em}%
}
\definecolor{best}{rgb}{0.82, 0.93, 0.82}
\definecolor{rowalt}{gray}{0.94}

\pagestyle{empty}
"""


def _make_standalone(
    fragment: str, caption: str, label: str, width: str, height: str
) -> str:
    """Wrap a tabular-only fragment into a self-contained standalone document."""
    head = (
        _PREAMBLE.replace("{width}", width)
        .replace("{height}", height)
        .replace("{babel_lang}", tt("babel_lang"))
    )
    return "\n".join(
        [
            head,
            r"\begin{document}",
            r"\begin{preview}",
            r"\begin{minipage}{\textwidth}",
            r"\centering",
            r"\captionof{table}{" + caption + r"}",
            r"\label{" + label + r"}",
            fragment,
            r"\end{minipage}",
            r"\end{preview}",
            r"\end{document}",
        ]
    )


# ── Value formatters ──────────────────────────────────────────────────────────


def _cell(val: str, bold: bool = False) -> str:
    return r"\textbf{" + val + r"}" if bold else val


def fmt_T(val: float, sd: float = float("nan")) -> str:
    """Mean wall-clock, with the spread of the runs it averages.

    The chapter orders strategies by these cells, sometimes on margins of a
    couple of percent, and a mean of three runs printed alone gives a reader no
    way to tell an ordering from a coin flip. The spread is what says whether
    the gap above is a result.

    The spread follows the mean's precision, except where that would round it
    to zero: a run of 156 s that varied by 0.4 s is a very repeatable run, and
    printing it as a spread of zero claims something stronger — no dispersion at all —
    about a measurement of three.
    """
    if math.isnan(val):
        return "---"
    txt = f"{val:.0f}" if val >= 100 else f"{val:.1f}"
    if math.isnan(sd):
        return txt
    spread = f"{sd:.0f}" if val >= 100 else f"{sd:.1f}"
    if float(spread) == 0 and sd > 0:
        spread = f"{sd:.1f}" if val >= 100 else f"{sd:.2f}"
    return txt + r"\,\sd{" + spread + "}"


def fmt_util(val: float) -> str:
    if math.isnan(val):
        return "---"
    return f"{val:.1f}"


def fmt_spd(val: float, best: bool = False) -> str:
    if math.isnan(val):
        return "---"
    txt = f"{val:.2f}$\\times$"
    return _cell(txt, bold=best)


def _samples_agg(df: pd.DataFrame) -> dict[str, Any]:
    """``total_samples`` for the aggregation, when the results carry it.

    Every run this project recorded does; a frame assembled by hand for a test,
    or a CSV from before the column existed, does not, and a table that refuses
    to be built over that is worse than one with a dash in a column.
    """
    return {"total_samples": ("total_samples", "mean")} if "total_samples" in df else {}


def _samples_per_joule(agg: pd.DataFrame) -> pd.Series:
    """Efficiency per aggregated cell, or NaN where the samples are missing."""
    if "total_samples" not in agg:
        return pd.Series(np.nan, index=agg.index)
    return agg["total_samples"] / agg["energy_group"].replace(0, np.nan)


def fmt_eff(val: float) -> str:
    """Samples per joule, in the width of a column.

    Three digits and no more: the suite runs from 8 samples/J to 15 000, and
    the reader compares within a row rather than counting digits across one.
    """
    if math.isnan(val):
        return "---"
    if val >= 9_999.5:
        return f"{val / 1e3:.1f}k"
    if val >= 999.5:
        return f"{val / 1e3:.2f}k"
    return f"{val:.0f}" if val >= 100 else f"{val:.1f}"


def fmt_thr(val: float) -> str:
    """Samples per second, in thousands.

    Only the HPO table carries it, because only there do the strategies
    process different amounts of work: a scheduler that prunes trains fewer
    samples, so the time it saves is not comparable and the rate is. In the
    other eleven experiments every strategy runs the same samples and the rate
    is the reciprocal of the time.
    """
    if math.isnan(val):
        return "---"
    return f"{val / 1e3:.1f}k"


def fmt_vram(val_mb: float) -> str:
    if math.isnan(val_mb):
        return "---"
    return f"{val_mb / 1024:.1f}"


# ── Registry helpers ──────────────────────────────────────────────────────────


@lru_cache(maxsize=1)
def load_registry() -> dict[str, Any]:
    """Experiment definitions, used for display names (model, dataset, type).

    Only *labels* come from here. Anything that describes what a run actually
    did — K, size, mode — is read from the results file instead: taking those
    from the registry would relabel historical runs with today's config the
    moment an experiment is edited.
    """
    from gen.campaign import catalogue

    return catalogue()


def get_k(cfg: dict[str, Any]) -> int:
    """How many jobs the experiment expands into — the workload knows."""
    from gen.campaign import job_count

    try:
        return job_count(cfg)
    except (ValueError, NotImplementedError):
        return 0


# ── Data loading ──────────────────────────────────────────────────────────────


def _seq_util_from_individual(
    individual: pd.DataFrame | None,
) -> pd.DataFrame:
    """Compute seq gpu_util_mean per (exp_id, compile) from per-job rows.

    seq's group-level ``gpu_util_mean`` is NaN by design (the device monitor
    runs per job in sequential mode), so we aggregate the per-job means
    weighted by ``total_time_s`` to recover a single seq utilisation
    figure.  Returns an empty DataFrame when individual data is missing.
    """
    if individual is None or individual.empty:
        return pd.DataFrame(columns=["exp_id", "compile", "gpu_util_mean"])
    sub = individual[individual["executor"] == baseline_slug()].copy()
    if sub.empty or "gpu_util_mean" not in sub.columns:
        return pd.DataFrame(columns=["exp_id", "compile", "gpu_util_mean"])
    sub["w"] = sub.get("total_time_s", pd.Series(1.0, index=sub.index)).fillna(1.0)
    sub["weighted"] = sub["gpu_util_mean"] * sub["w"]
    return (
        sub.groupby(["exp_id", "compile"])
        .apply(
            lambda d: pd.Series(
                {
                    "gpu_util_mean": (
                        (d["weighted"].sum() / d["w"].sum())
                        if d["w"].sum() > 0
                        else float("nan")
                    )
                }
            ),
            include_groups=False,
        )
        .reset_index()
    )


def load_base(
    groups_path: Path | pd.DataFrame,
    individual: pd.DataFrame | None = None,
) -> pd.DataFrame:
    """Ensemble + CV rows for seq and all BASE_PARALLEL executors."""
    all_execs = [baseline_slug()] + [key for key, _ in BASE_PARALLEL]
    df = (
        groups_path
        if isinstance(groups_path, pd.DataFrame)
        else pd.read_csv(groups_path)
    )
    # Same mode set the base figures use, or the table and the figure beside it
    # would disagree about which experiments the comparison covers.
    sub = df[
        df["executor"].isin(all_execs) & df["mode"].isin(unscheduled_modes())
    ].copy()
    agg = (
        sub.groupby(["exp_id", "executor", "compile"])
        .agg(
            T_group=("T_group", "mean"),
            T_sd=("T_group", "std"),
            energy_group=("energy_group", "mean"),
            gpu_util_mean=("gpu_util_mean", "mean"),
            vram_peak_mb=("vram_peak_mb", "mean"),
            **_samples_agg(sub),
        )
        .reset_index()
    )
    # What the efficiency figure draws, in the units the figure gave up when it
    # went relative: the table is where the magnitude lives now.
    agg["samples_per_j"] = _samples_per_joule(agg)
    # Recomputed from the totals rather than averaged: a mean of per-run rates
    # is not the rate of the group, and this table is the one place where the
    # amount of work differs between rows.
    if {"total_samples", "T_group"} <= set(agg.columns):
        agg["throughput_group"] = agg["total_samples"] / agg["T_group"]
    seq_util = _seq_util_from_individual(individual)
    if not seq_util.empty:
        agg = agg.merge(
            seq_util, on=["exp_id", "compile"], how="left", suffixes=("", "_ind")
        )
        seq_mask = agg["executor"] == baseline_slug()
        agg.loc[seq_mask, "gpu_util_mean"] = agg.loc[seq_mask, "gpu_util_mean_ind"]
        agg = agg.drop(columns=["gpu_util_mean_ind"])
    return agg


def load_hpo(
    groups_path: Path | pd.DataFrame,
    individual: pd.DataFrame | None = None,
) -> pd.DataFrame:
    """HPO rows: seq + MPS + all Ray schedulers + non-Ray HPO executors."""
    all_execs = [baseline_slug()] + parallel_slugs()
    df = (
        groups_path
        if isinstance(groups_path, pd.DataFrame)
        else pd.read_csv(groups_path)
    )
    sub = df[df["executor"].isin(all_execs) & (df["mode"] == "hpo")].copy()

    def _series(row: pd.Series) -> str:
        try:
            spec = get_executor(row["executor"])
        except ValueError:
            # A results file from a checkout that had an executor this one does
            # not: keep the raw value rather than dropping the row silently.
            return str(row["executor"])
        if spec.baseline:
            return spec.slug
        if spec.supports_scheduler:
            return str(row["scheduler"])
        return spec.slug

    sub["series"] = sub.apply(_series, axis=1)
    agg = (
        sub.groupby(["exp_id", "series", "compile"])
        .agg(
            T_group=("T_group", "mean"),
            T_sd=("T_group", "std"),
            energy_group=("energy_group", "mean"),
            gpu_util_mean=("gpu_util_mean", "mean"),
            vram_peak_mb=("vram_peak_mb", "mean"),
            **_samples_agg(sub),
        )
        .reset_index()
    )
    # What the efficiency figure draws, in the units the figure gave up when it
    # went relative: the table is where the magnitude lives now.
    agg["samples_per_j"] = _samples_per_joule(agg)
    # Recomputed from the totals rather than averaged: a mean of per-run rates
    # is not the rate of the group, and this table is the one place where the
    # amount of work differs between rows.
    if {"total_samples", "T_group"} <= set(agg.columns):
        agg["throughput_group"] = agg["total_samples"] / agg["T_group"]
    seq_util = _seq_util_from_individual(individual)
    if not seq_util.empty:
        agg = agg.merge(
            seq_util, on=["exp_id", "compile"], how="left", suffixes=("", "_ind")
        )
        seq_mask = agg["series"] == baseline_slug()
        agg.loc[seq_mask, "gpu_util_mean"] = agg.loc[seq_mask, "gpu_util_mean_ind"]
        agg = agg.drop(columns=["gpu_util_mean_ind"])
    return agg


# ── Shared helpers ────────────────────────────────────────────────────────────


def _exec_rows(
    key: str,
    name: str,
    T_data: dict[str, dict[bool, float]],
    U_data: dict[str, dict[bool, float]],
    E_data: dict[str, dict[bool, float]],
    T_seq: float,
    best_cell: tuple[str, bool] | None,
    X_data: dict[str, dict[bool, float]] | None = None,
    S_data: dict[str, dict[bool, float]] | None = None,
) -> list[tuple[str, str, list[str]]]:
    """One executor's two rows: its label, then time/util/speedup for each compile axis.

    Two rows, one per compile configuration, where this used to return one row
    of two blocks. The figures put the factor inside the panel and the tables
    split it into halves, which is one factor drawn two opposite ways in the
    same chapter; the halves also invited reading across them, and they are the
    two things this table is least able to compare — the reader has to hold a
    row and find its twin eight columns away.

    Shared by both merged tables. They differ in which series they list and how
    many identity columns come first, not in how a row is measured — and while
    this was written out twice, every change to it had to be made twice too.

    Every speedup divides by the same *T_seq*, the sequential run that did not
    compile, which is the denominator the figures take their multiples against.
    Matched per column instead, the two halves of the table answer different
    questions and stop being comparable side by side: where compiling costs the
    baseline more than it costs the strategy, the strategy reads as a win even
    though its own time grew. E07 was the case that showed it — 1.63x in the
    compiled column, 0.81x against the run that did not compile.

    One highlight per experiment, for the same reason. With a single
    denominator the cells sit on one scale, so exactly one of them is fastest;
    one per column would again be ranking within halves that are not alike.
    """
    best_key = best_cell[0] if best_cell else None
    exec_label = name
    cells: list[str] = []
    rows: list[tuple[str, str, list[str]]] = []
    for c in (False, True):
        T = T_data[key][c]
        S = S_data[key][c] if S_data else float("nan")
        U = U_data[key][c]
        E = E_data[key][c]
        spd = T_seq / T if (T > 0 and not math.isnan(T_seq)) else float("nan")

        if key == baseline_slug():
            # The uncompiled baseline is the denominator, so its own speedup is
            # 1 by construction and reads as noise. The compiled one is not: it
            # is what explains a strategy losing ground when it compiles.
            cells = [fmt_T(T, S), fmt_util(U), fmt_eff(E), fmt_spd(spd) if c else "---"]
            if X_data is not None:
                cells.insert(1, fmt_thr(X_data[key][c]))
        elif best_cell != (key, c):
            cells = [fmt_T(T, S), fmt_util(U), fmt_eff(E), fmt_spd(spd)]
            if X_data is not None:
                cells.insert(1, fmt_thr(X_data[key][c]))
        else:
            # Without a baseline there is no speedup to be best at, and a
            # highlighted "---" reads as a result.
            cells = [
                r"\cellcolor{best}" + _cell(fmt_T(T, S), bold=True),
                *(
                    [r"\cellcolor{best}" + _cell(fmt_thr(X_data[key][c]), bold=True)]
                    if X_data is not None
                    else []
                ),
                r"\cellcolor{best}" + _cell(fmt_util(U), bold=True),
                r"\cellcolor{best}" + _cell(fmt_eff(E), bold=True)
                if not math.isnan(E)
                else fmt_eff(E),
                r"\cellcolor{best}" + _cell(fmt_spd(spd), bold=True)
                if not math.isnan(spd)
                else fmt_spd(spd),
            ]
        # The name spans its two rows instead of being repeated or left blank.
        # Repeated it reads as two executors; blank it leaves the highlight
        # with an empty cell at its left edge, which reads as a stray block.
        mark = tt("compile_yes_mark") if c else tt("compile_no_mark")
        highlight = best_cell == (key, c)
        name_cell = (
            rf"\multirow{{2}}{{*}}{{{_cell(exec_label, bold=key == best_key)}}}"
            if not c
            else ""
        )
        if highlight:
            mark = r"\cellcolor{best}" + _cell(mark, bold=True)
        rows.append((name_cell, mark, cells))
    return rows


def _best_of[K](times: Mapping[K, float]) -> K | None:
    """The key of the smallest time, or None when every one of them is NaN.

    Keyed by executor slug where a table ranks one compile configuration, and
    by ``(slug, compiled)`` in the merged ones, which rank across both.
    """
    valid = {k: v for k, v in times.items() if not math.isnan(v)}
    return min(valid, key=lambda k: valid[k]) if valid else None


def _exec_names_phrase(names: list[str]) -> str:
    conj = tt("and_connector")
    if len(names) == 1:
        return names[0]
    if len(names) == 2:
        return f"{names[0]} {conj} {names[1]}"
    return ", ".join(names[:-1]) + f" {conj} {names[-1]}"


def _legend_block(extra_lines: list[str] | None = None) -> str:
    lines = [
        tt("legend_n"),
        tt("legend_t"),
        tt("legend_u"),
        tt("legend_eff"),
        tt("legend_spd"),
    ]
    if extra_lines:
        lines.extend(extra_lines)
    return "\n".join(lines)


# ── Merged base table (ensemble+CV) ───────────────────────────────────────────


def gen_base_merged_tex(
    agg: pd.DataFrame,
    reg: dict[str, Any],
    parallel: list[tuple[str, str]] | None = None,
    out_format: str = "tex",
    gpu_name: str | None = None,
    workload: str | None = None,
) -> str:
    """Merged base table: two rows per executor, one per compile configuration.

    *workload* restricts it to one type. Eleven experiments of eight rows is
    eighty-eight, which runs onto a second page and reads cramped on both;
    split by the axis the chapter groups on, each table is one workload and
    fits where it is discussed.

    *parallel*: parallel executors to include below seq; defaults to ``BASE_PARALLEL``.
    *out_format*: ``"tex"`` returns a tabular-only fragment for ``\\input{}``;
    ``"pdf"`` wraps the fragment in a standalone preview document.
    *gpu_name*: the device these runs came from, which is what says how much
    VRAM a size class costs per job. Absent, the size headers carry no figure.
    """
    if parallel is None:
        parallel = BASE_PARALLEL
    if workload is not None:
        reg_all = load_registry()
        keep = {e for e in agg["exp_id"] if reg_all.get(e, {}).get("type") == workload}
        agg = agg[agg["exp_id"].isin(keep)]

    all_execs: list[tuple[str, str]] = [_baseline_row()] + list(parallel)

    def get(exp_id: str, executor: str, compile_: bool, col: str) -> float:
        r = agg[
            (agg["exp_id"] == exp_id)
            & (agg["executor"] == executor)
            & (agg["compile"] == compile_)
        ]
        if r.empty or col not in r:
            # A column the results predate — efficiency, before the samples
            # were recorded — reads as a dash rather than as a crash.
            return float("nan")
        return float(r[col].iloc[0])

    body: list[str] = [
        r"\begingroup",
        r"\scriptsize",
        r"\renewcommand{\arraystretch}{1.2}",
        # Eleven columns now that the compile factor is a row and not a second
        # block of eight. 5.2 pt of gutter leaves both tables -- ensemble at
        # 15.6 cm, CV at 15.9 -- just inside the 16 cm measure of the document,
        # without touching the body size; `adjustbox` centres what is left.
        r"\setlength{\tabcolsep}{5.2pt}",
        r"\begin{adjustbox}{center}",
        r"\begin{tabular}{@{} l l l c c l c r r r r @{}}",
        r"\toprule",
        (
            f"\\textbf{{{tt('col_exp')}}} & \\textbf{{{tt('col_model')}}} & "
            f"\\textbf{{{tt('col_dataset')}}} & \\textbf{{{tt('col_size')}}} & "
            f"\\textbf{{{tt('col_n')}}} & \\textbf{{{tt('col_executor')}}} & "
            f"\\textbf{{{tt('col_compile')}}} & "
            f"\\textbf{{{tt('col_time')}}}\\,(s) & \\textbf{{$U$\\,(\\%)}} & \\textbf{{{tt('col_eff')}}}\\,{tt('unit_eff')} & \\textbf{{Spd}} \\\\"
        ),
        r"\midrule",
    ]

    grouped = group_by_workload(reg, sorted(set(agg["exp_id"])))
    size_keys = list(grouped)

    for size_idx, size in enumerate(size_keys):
        exps = grouped[size]

        alt = False
        for i, exp_id in enumerate(exps):
            cfg = reg.get(exp_id, {})
            model, dataset, _tipo = exp_cells(cfg)
            # The type is the row group now; the column it used to fill
            # carries the size class, which nothing else reports.
            tam = SIZE_CELLS.get(cfg.get("size") or "", "---")
            K = get_k(cfg)

            # Pull T/U for every (executor, compile) cell.
            T_data: dict[str, dict[bool, float]] = {}
            S_data: dict[str, dict[bool, float]] = {}
            U_data: dict[str, dict[bool, float]] = {}
            E_data: dict[str, dict[bool, float]] = {}
            for key, _ in all_execs:
                T_data[key] = {c: get(exp_id, key, c, "T_group") for c in (False, True)}
                S_data[key] = {c: get(exp_id, key, c, "T_sd") for c in (False, True)}
                U_data[key] = {
                    c: get(exp_id, key, c, "gpu_util_mean") for c in (False, True)
                }
                E_data[key] = {
                    c: get(exp_id, key, c, "samples_per_j") for c in (False, True)
                }

            # The one denominator for the whole row block: the seq run that did
            # not compile (fall back compile→nocompile when it is missing).
            T_seq = T_data[baseline_slug()][False]
            if math.isnan(T_seq):
                T_seq = T_data[baseline_slug()][True]

            # Best parallel cell of the experiment — one, across both compile
            # axes, now that they share a denominator (drives green highlight).
            best_cell = _best_of(
                {(k, c): T_data[k][c] for k, _ in parallel for c in (False, True)}
            )

            first = True
            for key, name in all_execs:
                for exec_label, mark, cells in _exec_rows(
                    key, name, T_data, U_data, E_data, T_seq, best_cell, S_data=S_data
                ):
                    info = (
                        [exp_id, model, dataset, tam, str(K)]
                        if first
                        else ["", "", "", "", ""]
                    )
                    first = False
                    body.append(" & ".join(info + [exec_label, mark] + cells) + r" \\")

            if i < len(exps) - 1:
                body.append(r"\addlinespace[2pt]")
            alt = not alt

        if size_idx < len(size_keys) - 1:
            body.append(r"\midrule")

    body += [
        r"\bottomrule",
        r"\end{tabular}",
        r"\end{adjustbox}",
        r"",
        r"\vspace{6pt}",
        (r"\noindent{\scriptsize" "\n" + _legend_block() + "\n" r"}"),
        r"\endgroup",
    ]
    fragment = "\n".join(body)

    if out_format == "tex":
        return fragment

    exec_names = _exec_names_phrase([name for _, name in parallel])
    caption = tt("caption_base_merged").format(exec_names=exec_names)
    return _make_standalone(fragment, caption, "tab:base", "280mm", "180mm")


# ── Merged HPO table ──────────────────────────────────────────────────────────


def gen_hpo_merged_tex(
    agg: pd.DataFrame,
    reg: dict[str, Any],
    hpo_series: list[tuple[str, str]] | None = None,
    out_format: str = "tex",
    gpu_name: str | None = None,
    experiments: list[str] | None = None,
) -> str:
    """Merged HPO table: one row per series, sin/con torch.compile blocks.

    *gpu_name*: as in :func:`gen_base_merged_tex` — the device whose profiles
    the size headers quote.
    """
    if hpo_series is None:
        hpo_series = HPO_SERIES

    if experiments is not None:
        agg = agg[agg["exp_id"].isin(experiments)]

    all_rows: list[tuple[str, str]] = [_baseline_row()] + [
        (key, _hpo_row_label(key, name)) for key, name in hpo_series
    ]

    def get(exp_id: str, series: str, compile_: bool, col: str) -> float:
        r = agg[
            (agg["exp_id"] == exp_id)
            & (agg["series"] == series)
            & (agg["compile"] == compile_)
        ]
        if r.empty or col not in r:
            # A column the results predate — efficiency, before the samples
            # were recorded — reads as a dash rather than as a crash.
            return float("nan")
        return float(r[col].iloc[0])

    body: list[str] = [
        r"\begingroup",
        r"\scriptsize",
        # Full-page table: forty-eight rows at 1.2 of row spacing ran past the
        # bottom margin, and twelve columns at 5 pt ran past the 16 cm measure
        # into both margins. These two values keep it inside on both axes.
        r"\renewcommand{\arraystretch}{1.1}",
        r"\setlength{\tabcolsep}{3.2pt}",
        r"\begin{adjustbox}{center}",
        r"\begin{tabular}{@{} l l l c c l c r r r r r @{}}",
        r"\toprule",
        (
            f"\\textbf{{{tt('col_exp')}}} & \\textbf{{{tt('col_model')}}} & "
            f"\\textbf{{{tt('col_dataset')}}} & \\textbf{{{tt('col_size')}}} & "
            f"\\textbf{{{tt('col_n')}}} & "
            f"\\textbf{{{tt('col_executor')}}} & "
            f"\\textbf{{{tt('col_compile')}}} & "
            f"\\textbf{{{tt('col_time')}}}\\,(s) & \\textbf{{{tt('col_thr')}}}\\,{tt('unit_thr')} & \\textbf{{$U$\\,(\\%)}} & \\textbf{{{tt('col_eff')}}}\\,{tt('unit_eff')} & \\textbf{{Spd}} \\\\"
        ),
        r"\midrule",
    ]

    size_to_exps = group_by_workload(reg, sorted(set(agg["exp_id"])))
    size_keys = list(size_to_exps)
    for size_idx, size in enumerate(size_keys):
        exps = size_to_exps[size]

        alt = False
        for i, exp_id in enumerate(exps):
            cfg = reg.get(exp_id, {})
            model, dataset, _tipo = exp_cells(cfg)
            tam = SIZE_CELLS.get(cfg.get("size") or "", "---")
            K = get_k(cfg)

            T_data: dict[str, dict[bool, float]] = {}
            S_data: dict[str, dict[bool, float]] = {}
            U_data: dict[str, dict[bool, float]] = {}
            E_data: dict[str, dict[bool, float]] = {}
            X_data: dict[str, dict[bool, float]] = {}
            for key, _ in all_rows:
                T_data[key] = {c: get(exp_id, key, c, "T_group") for c in (False, True)}
                S_data[key] = {c: get(exp_id, key, c, "T_sd") for c in (False, True)}
                U_data[key] = {
                    c: get(exp_id, key, c, "gpu_util_mean") for c in (False, True)
                }
                E_data[key] = {
                    c: get(exp_id, key, c, "samples_per_j") for c in (False, True)
                }
                X_data[key] = {
                    c: get(exp_id, key, c, "throughput_group") for c in (False, True)
                }

            T_seq = T_data[baseline_slug()][False]
            if math.isnan(T_seq):
                T_seq = T_data[baseline_slug()][True]

            best_cell = _best_of(
                {(k, c): T_data[k][c] for k, _ in hpo_series for c in (False, True)}
            )

            first = True
            for key, name in all_rows:
                for exec_label, mark, cells in _exec_rows(
                    key, name, T_data, U_data, E_data, T_seq, best_cell, X_data, S_data
                ):
                    info = (
                        [exp_id, model, dataset, tam, str(K)]
                        if first
                        else ["", "", "", "", ""]
                    )
                    first = False
                    body.append(" & ".join(info + [exec_label, mark] + cells) + r" \\")

            if i < len(exps) - 1:
                body.append(r"\addlinespace[2pt]")
            alt = not alt

        if size_idx < len(size_keys) - 1:
            body.append(r"\midrule")

    # Legend: replace generic legend_n with HPO trial-count variant + series notes.
    # A note per series that has one. Which series exist comes from the
    # registry, so the ones with a written note are whatever i18n holds a
    # ``series_<key>`` for — a plugin's executor contributes a row and no note
    # rather than a KeyError.
    # No per-series note. What MPS is, and what each of Ray's schedulers does,
    # is the chapter's business and the chapter says it; a table legend that
    # repeats it is a second, shorter, worse copy — and this legend competes
    # with fifty-six rows for the page.
    legend_lines = [
        tt("legend_n_hpo"),
        tt("legend_t"),
        tt("legend_u"),
        tt("legend_eff"),
        tt("legend_spd"),
    ]
    body += [
        r"\bottomrule",
        r"\end{tabular}",
        r"\end{adjustbox}",
        r"",
        r"\vspace{6pt}",
        (r"\noindent{\scriptsize" "\n" + "\n".join(legend_lines) + "\n" r"}"),
        r"\endgroup",
    ]
    fragment = "\n".join(body)

    if out_format == "tex":
        return fragment

    # Caption: exec_names is the union of executors backing the rows.
    top_groups: list[str] = []
    for key, _ in hpo_series:
        exec_key = HPO_SERIES_EXECUTOR.get(key, key)
        label = EXECUTOR_LABELS.get(exec_key, exec_key)
        if label not in top_groups:
            top_groups.append(label)
    exec_names = _exec_names_phrase(top_groups)
    has_ray = "Ray" in top_groups
    ray_note = tt("caption_ray_note") if has_ray else ""
    caption = tt("caption_hpo_merged").format(exec_names=exec_names, ray_note=ray_note)
    return _make_standalone(fragment, caption, "tab:hpo", "280mm", "200mm")


# ── LaTeX compilation ─────────────────────────────────────────────────────────


@lru_cache(maxsize=1)
def _find_tectonic() -> str | None:
    """The LaTeX engine, or None when this machine has none.

    None rather than an exception: the ``.tex`` fragment is the artifact the
    thesis includes, and the PDF is a convenience for looking at it. A machine
    without a TeX toolchain — a GPU box, CI — should still produce the tables.
    """
    which = shutil.which("tectonic")
    if which:
        return which
    fallback = "/opt/homebrew/bin/tectonic"
    return fallback if Path(fallback).exists() else None


def compile_and_clean(tex_path: Path) -> None:
    """Compile *tex_path* with tectonic; on success delete the .tex source."""
    tectonic = _find_tectonic()
    if tectonic is None:
        print(
            f"  [tables] tectonic not installed — {tex_path.name} written, "
            f"no PDF rendered."
        )
        return
    result = subprocess.run(
        [tectonic, tex_path.name],
        cwd=tex_path.parent,
        capture_output=True,
        text=True,
    )
    for line in (result.stdout + result.stderr).splitlines():
        if line.strip():
            print(f"    {line}")
    if result.returncode != 0:
        print(f"  ERROR: tectonic failed for {tex_path.name} (rc={result.returncode})")
    else:
        print(f"  Compiled → {tex_path.with_suffix('.pdf').name}")
        tex_path.unlink()


def emit_table(
    out_dir: Path,
    stem: str,
    fragment_tex: str,
    standalone_tex: str,
) -> None:
    """Write the ``\\input{}`` fragment and compile a standalone preview PDF."""
    out_dir.mkdir(parents=True, exist_ok=True)

    fragment_path = out_dir / f"{stem}.tex"
    fragment_path.write_text(fragment_tex, encoding="utf-8")
    print(f"  Wrote → {fragment_path.name}")

    standalone_path = out_dir / f"{stem}_standalone.tex"
    standalone_path.write_text(standalone_tex, encoding="utf-8")
    compile_and_clean(standalone_path)
    final_pdf = out_dir / f"{stem}_standalone.pdf"
    if final_pdf.exists():
        final_pdf.rename(out_dir / f"{stem}.pdf")


# ── Main ──────────────────────────────────────────────────────────────────────
