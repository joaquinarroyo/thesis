"""Quality-invariance plots: do the strategies degrade what the models learn?

The claim the thesis needs is not "the accuracies are similar" but something
stronger and checkable: **the gap between strategies is smaller than the gap
the sequential baseline shows against itself** across repeated runs. So every
panel plots the difference against sequential and draws the baseline's own
run-to-run spread as a band. A point inside the band is indistinguishable from
noise.

Three deliberate choices, all of which have to travel with the figure or the
numbers cannot be read:

* **Every job counts, in HPO too.** The question is whether a model trained
  under a strategy learns what the same model learns alone, and every trial of
  a search is such a model. The trials are the same configurations under every
  executor (same learning rate, batch size and seed), so the mean over them is
  the mean of per-configuration differences. The best trial used to stand in
  for the search; whether the best configuration *coincides* is a separate
  question, printed by ``best_config_agreement`` for the text.
* **Ray under FIFO in HPO.** Ray runs four schedulers there, but only FIFO
  trains every trial to the end, which is what the other three executors do.
  Comparing against a pruning scheduler would be comparing different amounts
  of work. What pruning costs and buys belongs with the HPO timing results.
* **Regression reported, not plotted.** In E05 and E06 the training is bit-for-bit
  deterministic: sequential, MPS and Ray return the identical R² to ten decimal
  places, and the unified model sits +0.08 pp away because vmap reorders the reductions.
  Drawn, that is a row of invisible bars; the numbers are printed to stdout and
  belong in a sentence.

Outputs in out_dir/, one pair per torch.compile setting -- the numerics differ
between them, so the invariance has to be shown for each rather than assumed to
carry. The pairs share y limits, because the document stacks them:

  quality_accuracy.png          -- Δ accuracy vs. sequential, over the
                                   baseline's band, uncompiled
  quality_loss.png              -- the same for loss, as a relative change.
                                   Loss is more sensitive than accuracy -- it
                                   marks 4 cells against 3 -- because it moves
                                   without a prediction having to cross to the
                                   other side.
  quality_accuracy_compile.png  -- the accuracy panel on the compiled cut
  quality_loss_compile.png      -- the loss panel on the compiled cut

Drawn by ``gen/plots/quality.py``.
"""

from __future__ import annotations

from pathlib import Path
from statistics import mean, stdev
from typing import Any

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.axes import Axes

from fugue_thesis.gen.campaign import (
    CATALOGUE,
    baseline_slug,
    parallel_slugs,
    pruning_schedulers,
)
from fugue_thesis.gen.core.plotter import (
    EXECUTOR_COLORS,
    EXECUTOR_LABELS,
    FIG_HEIGHT_IN,
    FIG_WIDTH_IN,
    _save,
    keys_above,
    style_axes,
)
from fugue_thesis.gen.core.results import main_runs, results
from fugue_thesis.gen.core.strings import pt


def regression_experiments(reg: dict[str, Any] | None = None) -> set[str]:
    """Experiments whose 'accuracy' is an R², not a hit rate.

    Read off each definition's ``task`` instead of a literal pair of ids: which
    experiments regress is a property of what they train, and the two lists
    diverge the moment somebody adds one.
    """
    registry = reg if reg is not None else CATALOGUE
    return {
        exp_id
        for exp_id, cfg in registry.items()
        if cfg.get("task") == "regression"
        or (
            cfg.get("models")
            and all(e.get("task") == "regression" for e in cfg["models"])
        )
    }


COMPARED = tuple(parallel_slugs())
# Half-width of the baseline band, in standard deviations. Two, not one:
# under normal noise a ±1σ band leaves about a third of the points outside by
# construction, so a mark for "outside the band" would carry no information --
# with ±1σ this figure starred 9 of 39 bars, fewer than chance alone predicts.
# At ±2σ the expected rate drops to ~5%. With n=3 the deviation itself is a
# crude estimate, so the band is indicative and not a formal test; the text
# says so.
BAND_SIGMAS = 2.0


def _csv_metrics(
    individual: pd.DataFrame, group_id: str
) -> tuple[list[float], list[float]]:
    """Per-job validation accuracy and loss of one group, from master_individual.

    These used to be read by globbing each run's ``metrics.json``. That tree no
    longer exists: every metric is a column now, which is what stops a deleted
    results directory from taking the accuracies with it.
    """
    if individual.empty or "final_val_acc" not in individual.columns:
        return [], []
    rows = individual[individual["group_id"] == group_id]
    accs = rows["final_val_acc"].dropna().astype(float).tolist()
    losses = (
        rows["final_val_loss"].dropna().astype(float).tolist()
        if "final_val_loss" in rows.columns
        else []
    )
    return accs, losses


def collect(
    groups: pd.DataFrame,
    individual: pd.DataFrame | None = None,
) -> pd.DataFrame:
    """One row per (experiment, executor, run) with the run's quality score.

    Every workload averages its jobs, HPO included. See module docstring.
    """
    individual = pd.DataFrame() if individual is None else individual
    rows = []
    for r in groups.itertuples():
        accs, losses = _csv_metrics(individual, r.group_id)
        if not accs:
            continue
        acc, loss = mean(accs), (mean(losses) if losses else float("nan"))
        rows.append(
            {
                "exp_id": r.exp_id,
                "executor": r.executor,
                "mode": r.mode,
                "acc": acc,
                "loss": loss,
            }
        )
    return pd.DataFrame(rows)


def deltas(df: pd.DataFrame, column: str, relative: bool) -> pd.DataFrame:
    """One row per (experiment, executor) with every run's Δ against sequential.

    Keeps the individual runs, not just their mean: the baseline's own three
    points are what make the claim legible without asking the reader to trust
    an abstract band. ``vals`` holds one Δ per repetition -- per run, not per
    job, because in HPO the jobs differ enormously by design (that is the
    sweep) and their spread would say nothing about degradation.
    """
    out = []
    for exp_id, sub in df.groupby("exp_id"):
        seq = sub[sub.executor == baseline_slug()][column].tolist()
        if len(seq) < 2:
            continue
        base = mean(seq)
        for ex in (baseline_slug(), *COMPARED):
            vals = sub[sub.executor == ex][column].tolist()
            if not vals:
                continue
            deltas_pp = [
                (100 * (v - base) / abs(base) if relative else 100 * (v - base))
                for v in vals
            ]
            out.append({"exp_id": exp_id, "executor": ex, "vals": deltas_pp})
    return pd.DataFrame(out)


#: What identifies a configuration of a search across executors: the two
#: hyperparameters the sweeps vary. The seed follows the trial index, so it is
#: the same under every executor and adds nothing to the key.
CONFIG_KEY = ("lr", "batch_size")


def best_configs(groups: pd.DataFrame, individual: pd.DataFrame) -> pd.DataFrame:
    """The best configuration of each search, per (experiment, executor,
    scheduler, compile): the one with the highest accuracy averaged over the
    three runs, so that one lucky run does not pick it."""
    meta = groups[["group_id", "exp_id", "executor", "scheduler", "compile", "mode"]]
    jobs = individual.drop(
        columns=[c for c in ("exp_id", "executor", "compile") if c in individual]
    ).merge(meta, on="group_id")
    jobs = jobs[jobs["mode"] == "hpo"].dropna(subset=["final_val_acc"])
    by = ["exp_id", "executor", "scheduler", "compile"]
    acc = jobs.groupby([*by, *CONFIG_KEY], dropna=False)["final_val_acc"].mean()
    best = acc.groupby(level=by, dropna=False).idxmax()
    return pd.DataFrame(
        {
            "config": [tuple(ix[len(by) :]) for ix in best],
            "acc": acc.loc[best.tolist()].to_numpy(),
        },
        index=best.index,
    ).reset_index()


def best_config_agreement(groups: pd.DataFrame, individual: pd.DataFrame) -> None:
    """Print, for the text, whether each search lands on the configuration the
    sequential baseline lands on, and whether each pruning scheduler of Ray
    lands on the one FIFO does."""
    best = best_configs(groups, individual)
    if best.empty:
        return
    for (exp_id, compiled), sub in best.groupby(["exp_id", "compile"]):
        seq = sub[sub.executor == baseline_slug()]
        fifo = sub[(sub.executor == "ray") & (sub.scheduler == "fifo")]
        ref = seq.config.iloc[0] if not seq.empty else None
        ref_fifo = fifo.config.iloc[0] if not fifo.empty else None
        for r in sub.itertuples():
            against = ref_fifo if r.scheduler in pruning_schedulers() else ref
            print(
                f"    [best-config] {exp_id} compile={bool(compiled)} "
                f"{r.executor:14s} {str(r.scheduler):10s} {r.config} "
                f"acc={100 * r.acc:.1f} "
                f"{'=' if r.config == against else '≠'} reference {against}"
            )


def _threshold(by: dict[tuple[str, str], list[float]], e: str, ex: str) -> float:
    """Half-width of one cell's error bar: the detection threshold.

    A difference of two means has the variance of both, so the threshold is
    ``2·sqrt(sb² + sx²)`` and not ``2·sb``. Using the baseline alone made the
    criterion too tight and starred cells that a proper interval covers -- in
    the compiled branch, half of them.

    A baseline that returns the same number on all three runs makes ``sb = 0``.
    That is not an interval of width zero to be compared against, it is an
    estimate the three runs cannot produce: with no scatter to measure,
    nothing is distinguishable from it. Such a cell gets no bar and no star,
    rather than starring on any deviation at all, which is what a zero
    threshold did -- one of them for 0.08 points.
    """
    sb = stdev(by[(e, baseline_slug())])
    sx = stdev(by[(e, ex)]) if (e, ex) in by and len(by[(e, ex)]) > 1 else 0.0
    return float(BAND_SIGMAS * (sb**2 + sx**2) ** 0.5)


def _draw(ax: Axes, table: pd.DataFrame) -> None:
    """One bar per executor, each with its own detection interval.

    Bars rather than one dot per repetition: with nine experiments and four
    executors the dot version drew 108 marks and stopped being readable.

    The interval is drawn on the bar it judges. It used to be a grey band of
    the baseline's scatter behind each experiment, which the pastel bars hid
    and which was not the test anyway: the test is the bar's own threshold,
    and a bar is starred exactly when its error bar does not cross zero.
    """
    exps = sorted(table.exp_id.unique())
    x = list(range(len(exps)))
    by = {(r.exp_id, r.executor): r.vals for r in table.itertuples()}

    ax.axhline(0, color="0.4", lw=1, zorder=1)

    width = 0.26
    for i, ex in enumerate(COMPARED):
        vals = [mean(by[(e, ex)]) if (e, ex) in by else float("nan") for e in exps]
        errs = [_threshold(by, e, ex) if (e, ex) in by else 0.0 for e in exps]
        pos = [xi + (i - 1) * width for xi in x]
        ax.bar(
            pos,
            vals,
            width=width,
            label=EXECUTOR_LABELS.get(ex, ex),
            color=EXECUTOR_COLORS.get(ex),
            zorder=2,
        )
        # The tick at the centre marks the difference itself: the interval is
        # centred on it, not on zero, and without the tick the error bar read
        # as a threshold drawn off-centre.
        ax.errorbar(
            pos,
            vals,
            yerr=errs,
            fmt="_",
            markersize=7,
            markeredgewidth=1.4,
            color="#3a3a3a",
            ecolor="#3a3a3a",
            elinewidth=0.8,
            capsize=1.8,
            capthick=0.8,
            zorder=3,
        )
        # Star whatever the interval keeps clear of zero: those are the only
        # differences the data can tell apart from noise, so they are the only
        # ones the text has to account for. Past the end of the error bar, so
        # the star does not sit on the cap: the glyph rides high in its box,
        # and at -10 points below a negative bar it touched the cap.
        for xi, v, err in zip(pos, vals, errs):
            if pd.notna(v) and err > 0 and abs(v) > err:
                tip = v + err if v >= 0 else v - err
                ax.annotate(
                    "*",
                    (xi, tip),
                    textcoords="offset points",
                    xytext=(0, 3 if v >= 0 else -14),
                    ha="center",
                    fontsize=13,
                    zorder=4,
                )

    # The key entry for the intervals, drawn the way they are drawn.
    ax.errorbar(
        [],
        [],
        yerr=[],
        fmt="_",
        markersize=7,
        markeredgewidth=1.4,
        color="#3a3a3a",
        ecolor="#3a3a3a",
        elinewidth=0.8,
        capsize=1.8,
        label=pt("quality_band").format(sigmas=f"{BAND_SIGMAS:.0f}"),
    )
    ax.set_xticks(x)
    ax.set_xticklabels(exps)
    ax.set_xlim(-0.6, len(exps) - 0.4)
    ax.grid(axis="y", alpha=0.3, zorder=0)


def _span(tables: list[pd.DataFrame]) -> tuple[float, float] | None:
    """Y limits wide enough for every table, or None if there is nothing to draw.

    The compiled and uncompiled cuts are drawn as two figures the document
    stacks, so they are sized on the union of their marks, error bars
    included: read one above the other on separate scales, a taller bar in the
    lower panel would look like a larger deviation when it is a smaller one.
    """
    ends: list[float] = []
    for t in tables:
        if t.empty or "vals" not in t.columns:
            continue
        by = {(r.exp_id, r.executor): r.vals for r in t.itertuples()}
        for (e, ex), vals in by.items():
            if ex == baseline_slug() or (e, baseline_slug()) not in by:
                continue
            m, err = mean(vals), _threshold(by, e, ex)
            ends += [m - err, m + err]
    if not ends:
        return None
    lo, hi = min(ends), max(ends)
    pad = 0.12 * (hi - lo) if hi > lo else 1.0
    return lo - pad, hi + pad


def _figure(
    table: pd.DataFrame,
    ylabel: str,
    out_dir: Path,
    fname: str,
    ylim: tuple[float, float] | None = None,
) -> None:
    """Single panel: classification only.

    The regression pair (E05, E06) is left out on purpose. Its baseline repeats
    bit for bit --- deviation of exactly zero across the three passes --- and
    the strategies land within 0.1 pp, so the panel was a row of invisible
    marks. That is better stated in one sentence of the text than drawn.
    """
    if table.empty or "exp_id" not in table.columns:
        # Nothing to compare against the baseline: results with no sequential
        # runs, or none that recorded accuracy. Saying so beats an
        # AttributeError from an empty frame, which is what this did on the
        # first results set that was not this project's campaign.
        print(f"  [quality] no comparable runs for {fname} — skipping.")
        return
    fig, ax = plt.subplots(figsize=(FIG_WIDTH_IN, FIG_HEIGHT_IN), layout="constrained")
    _draw(ax, table)
    if ylim is not None:
        ax.set_ylim(*ylim)
    ax.set_ylabel(ylabel)
    ax.set_xlabel(pt("quality_xlabel"))
    style_axes(ax, grid="y")
    keys_above(ax, ax.get_legend_handles_labels()[0])
    _save(fig, out_dir, fname)


def generate(out_dir: Path) -> None:
    """The four parity figures: accuracy and loss, without and with compile.

    Drawn together because each pair shares its vertical range: the reader
    compares the un-compiled figure with the compiled one, and two figures
    sized on their own points would make the same height two numbers.
    """
    individual_raw = results().individual
    df = main_runs().groups
    best_config_agreement(df, main_runs().individual)
    # A pruning scheduler stops trials early, so its run did less work than
    # the executors it would be compared against. It trades accuracy for time
    # on purpose; that belongs with the HPO timing results, not in a figure
    # asking whether concurrency degrades what is learnt. Which schedulers
    # prune is the executor's own declaration, not "ray" and "fifo" spelled
    # out here.
    df = df[~df["scheduler"].isin(pruning_schedulers())]

    regression = regression_experiments()
    out_dir.mkdir(parents=True, exist_ok=True)

    # torch.compile changes the numerics -- CUDA Graph capture, and in the
    # unified model the ambient streams are dropped -- so the conclusion does
    # not carry from one cut to the other on its own. Both are drawn, one cut
    # per figure, and the reader is told which is which. Compile is not folded
    # into the panel as a series the way the timing figures do it: that would
    # be six bars per experiment over thirteen experiments, and this panel
    # already stopped being readable at 108 marks.
    cuts = [
        (False, ""),
        (True, "_compile"),
    ]
    tables: dict[tuple[bool, str], pd.DataFrame] = {}
    for compiled, _suffix in cuts:
        sub = df[df["compile"] == compiled]
        scores = collect(sub, individual_raw)
        clf = scores[~scores.exp_id.isin(regression)]
        tables[(compiled, "acc")] = deltas(clf, "acc", relative=False)
        tables[(compiled, "loss")] = deltas(clf, "loss", relative=True)

        if not compiled:
            # Reported in the text rather than plotted: with a bit-reproducible
            # baseline these are a row of invisible marks.
            reg = deltas(scores[scores.exp_id.isin(regression)], "acc", relative=False)
            for r in reg.itertuples():
                print(
                    f"    [regression] {r.exp_id} {r.executor:10s} "
                    f"Δ R² = {mean(r.vals):+.3f} pp"
                )

    # The smallest difference this design could have caught, per cell. The
    # chapter concludes that concurrency does not degrade quality, and that
    # conclusion is only as strong as what three runs can resolve: without
    # this number, "no difference detected" and "no difference" read alike.
    for compiled, _ in cuts:
        mdes = []
        for e in sorted(tables[(compiled, "acc")].exp_id.unique()):
            sub = tables[(compiled, "acc")]
            by_e = {r.executor: r.vals for r in sub[sub.exp_id == e].itertuples()}
            sb = stdev(by_e[baseline_slug()]) if baseline_slug() in by_e else 0.0
            for ex in COMPARED:
                if ex in by_e and len(by_e[ex]) > 1:
                    mdes.append(BAND_SIGMAS * (sb**2 + stdev(by_e[ex]) ** 2) ** 0.5)
        if mdes:
            mdes.sort()
            print(
                f"    [mde] compile={compiled}: minimum detectable difference "
                f"median {mdes[len(mdes) // 2]:.2f} pp, "
                f"range [{mdes[0]:.2f}, {mdes[-1]:.2f}] "
                f"({len(mdes)} cells)"
            )

    for metric, ylabel_key, stem in (
        ("acc", "quality_acc_ylabel", "quality_accuracy"),
        ("loss", "quality_loss_ylabel", "quality_loss"),
    ):
        span = _span([tables[(c, metric)] for c, _ in cuts])
        for compiled, suffix in cuts:
            _figure(
                tables[(compiled, metric)],
                pt(ylabel_key),
                out_dir,
                f"{stem}{suffix}.png",
                ylim=span,
            )
