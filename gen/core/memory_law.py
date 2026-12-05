"""How memory grows with the group size, fitted as ``a + b·K``.

A power law ``K^b`` over every experiment mixes models: the base every group
pays once (the framework's own reservations, the allocator's cache) is a
different share of the total in a ResNet-50 than in an MLP, and that share
flattens every exponent towards zero. A straight line in K separates the two
terms the mechanisms differ by: ``b``, the megabytes one more model adds, and
``a``, what the group costs before the first model.

It is fitted where nothing but K changes. The ensembles come in pairs that
train the same model on the same data with two committee sizes (E01/E02,
E03/E04, E05/E06), so each pair gives the line through its two means. The
other workloads change the batch, the folds or the search together with K and
cannot isolate it.

The memory is the steady peak (``VRAM_FIELD``): what PyTorch reserved after the
first epoch, summed over concurrent processes. It leaves the CUDA context out,
so MPS and Ray coincide here; what Ray pays on top, one context per process, is
in the device-wide peak, and the text gives it from there.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import cache
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from gen.campaign import CATALOGUE, baseline_slug, executor_slugs, job_count
from gen.core.comparison import every_workload
from gen.core.plotter import (
    COMPILED_BAR,
    EXECUTOR_COLORS,
    EXECUTOR_LABELS,
    EXECUTOR_MARKERS,
    FIG_HEIGHT_IN,
    FIG_WIDTH_IN,
    INK,
    SUMMARY_SIZE,
    _save,
    compile_marker_keys,
    keys_above,
    style_axes,
)
from gen.core.results import VRAM_FIELD
from gen.core.strings import pt

#: How a model is named on the panels and in the table, in reading order.
MODEL_LABELS = {"resnet18": "ResNet-18", "resnet50": "ResNet-50", "mlp": "MLP"}


@dataclass(frozen=True)
class Line:
    """``a + b·K`` through one ensemble pair, for one strategy and slice."""

    a: float
    b: float
    k: tuple[int, int]
    mb: tuple[float, float]


def ensemble_pairs() -> dict[str, tuple[str, str]]:
    """``{model: (smaller K, larger K)}``, the ensembles that differ only in K."""
    by_model: dict[tuple[str, str], list[str]] = {}
    for exp_id, cfg in CATALOGUE.items():
        if cfg.get("type") == "ensemble":
            key = (str(cfg["model"]), str(cfg["dataset"]))
            by_model.setdefault(key, []).append(exp_id)
    pairs = {}
    for (model, _dataset), exps in by_model.items():
        if len(exps) == 2:
            small, large = sorted(exps, key=lambda e: job_count(CATALOGUE[e]))
            pairs[model] = (small, large)
    return {m: pairs[m] for m in MODEL_LABELS if m in pairs}


@cache
def fits() -> dict[tuple[str, str, bool], Line]:
    """``{(model, executor, compiled): Line}`` over every ensemble pair."""
    groups = every_workload().groups
    means = groups.groupby(["exp_id", "executor", "compile"])[VRAM_FIELD].mean()
    out: dict[tuple[str, str, bool], Line] = {}
    for model, (small, large) in ensemble_pairs().items():
        k1, k2 = job_count(CATALOGUE[small]), job_count(CATALOGUE[large])
        for executor in executor_slugs():
            for compiled in (False, True):
                try:
                    m1 = float(means[(small, executor, compiled)])
                    m2 = float(means[(large, executor, compiled)])
                except KeyError:
                    continue
                if np.isnan(m1) or np.isnan(m2):
                    continue
                b = (m2 - m1) / (k2 - k1)
                out[(model, executor, compiled)] = Line(
                    m1 - b * k1, b, (k1, k2), (m1, m2)
                )
    return out


def ordered_executors() -> list[str]:
    """The baseline first, as the reference the others are read against."""
    base = baseline_slug()
    return [base, *[e for e in executor_slugs() if e != base]]


def plot(out_dir: Path) -> None:
    """One panel per model: memory against K, a line per strategy and slice."""
    lines = fits()
    models = list(ensemble_pairs())
    fig, axes = plt.subplots(
        1,
        len(models),
        figsize=(FIG_WIDTH_IN, FIG_HEIGHT_IN),
        layout="constrained",
    )
    axes = np.atleast_1d(axes)
    for ax, model in zip(axes, models):
        ks: list[int] = []
        for executor in ordered_executors():
            colour = EXECUTOR_COLORS.get(executor, "#999999")
            shape = EXECUTOR_MARKERS.get(executor, "o")
            for compiled in (False, True):
                line = lines.get((model, executor, compiled))
                if line is None:
                    continue
                ks = list(line.k)
                ax.plot(
                    line.k,
                    line.mb,
                    color=colour,
                    lw=1.8,
                    ls=(0, (4, 2)) if compiled else "-",
                    zorder=2,
                )
                ax.scatter(
                    line.k,
                    line.mb,
                    color=colour,
                    edgecolors=INK,
                    marker=shape,
                    s=SUMMARY_SIZE * 0.8,
                    linewidths=0.7,
                    hatch=COMPILED_BAR["hatch"] * 2 if compiled else None,
                    zorder=3,
                )
        ax.set_title(MODEL_LABELS[model], fontsize=9)
        if ks:
            span = ks[1] - ks[0]
            ax.set_xlim(ks[0] - 0.25 * span, ks[1] + 0.25 * span)
            ax.set_xticks(ks)
        ax.set_ylim(bottom=0)
        ax.set_xlabel(pt("vram_law_xlabel"), fontsize=8.5)
        style_axes(ax)
    axes[0].set_ylabel(pt("vram_law_ylabel"), fontsize=8.5)

    from matplotlib.lines import Line2D

    keys: list[object] = [
        Line2D(
            [0],
            [0],
            marker=EXECUTOR_MARKERS.get(e, "o"),
            color=EXECUTOR_COLORS.get(e, "#999999"),
            markerfacecolor=EXECUTOR_COLORS.get(e, "#999999"),
            markeredgecolor=INK,
            markersize=6,
            lw=1.8,
            label=EXECUTOR_LABELS.get(e, e),
        )
        for e in ordered_executors()
    ]
    keys_above(axes[0], keys + compile_marker_keys())
    _save(fig, out_dir, "tradeoff_vram_law.png")


def table_fragment() -> str:
    """``b`` and ``a`` per strategy and slice, one column pair per model."""
    lines = fits()
    models = list(ensemble_pairs())
    heads = " & ".join(
        rf"\multicolumn{{2}}{{c}}{{\textbf{{{MODEL_LABELS[m]}}}}}" for m in models
    )
    sub = " & ".join(r"$b$ & $a$" for _ in models)
    cols = " ".join("rr" for _ in models)
    out = [
        r"\begingroup",
        r"\small",
        r"\renewcommand{\arraystretch}{1.2}",
        rf"\begin{{tabular*}}{{\linewidth}}{{@{{\extracolsep{{\fill}}}} l c {cols} @{{}}}}",
        r"\toprule",
        rf"\textbf{{Estrategia}} & \textbf{{Compilado}} & {heads} \\",
        rf" & & {sub} \\",
        r"\midrule",
    ]
    for executor in ordered_executors():
        for compiled in (False, True):
            name = (
                rf"\multirow{{2}}{{*}}{{{EXECUTOR_LABELS.get(executor, executor)}}}"
                if not compiled
                else ""
            )
            mark = r"$\checkmark$" if compiled else r"$\times$"
            cells = []
            for model in models:
                line = lines.get((model, executor, compiled))
                cells += [f"{line.b:.0f}", f"{line.a:.0f}"] if line else ["--", "--"]
            out.append(rf"{name} & {mark} & {' & '.join(cells)} \\")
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
