"""The results every figure and table is drawn from, read once per process."""

from __future__ import annotations

import hashlib
import io
from dataclasses import dataclass
from functools import cache
from pathlib import Path

import pandas as pd

from gen.artifacts import code_hash
from gen.campaign import MAIN_GPU, profiles_dir, runs_dir
from gen.core.plotter import filter_by_gpu, keep_fullest_features


@dataclass(frozen=True)
class Results:
    groups: pd.DataFrame
    individual: pd.DataFrame


def inputs() -> tuple[Path, ...]:
    """The files a render reads. Their hash is what ``gen promote`` records."""
    return (
        runs_dir() / "master_groups.csv",
        runs_dir() / "master_individual.csv",
        profiles_dir() / "ram_profiles.json",
    )


@cache
def _contents() -> dict[Path, bytes]:
    """Every input, read once: the hash and the frames come from the same bytes."""
    return {path: path.read_bytes() for path in inputs()}


@cache
def fingerprint() -> str:
    """A short hash over every input and every generator, which names a render.

    Two previews drawn from the same results by different code are two
    renders: a change in how a ratio is divided changes the figure as surely
    as a change in the data does.
    """
    digest = hashlib.sha256()
    for path, data in _contents().items():
        digest.update(path.name.encode())
        digest.update(data)
    digest.update(code_hash().encode())
    return digest.hexdigest()[:16]


#: The memory every figure and table reads: the peak PyTorch reserved from the
#: end of the first epoch to the end of training, summed over concurrent
#: processes. The device-wide peak (``vram_peak_mb``) also holds the CUDA
#: contexts and the first step's cuDNN search, whose size depends on the memory
#: left free and does not bound what a job needs.
VRAM_FIELD = "vram_steady_mb"


def _steady_from_fifo(groups: pd.DataFrame) -> pd.DataFrame:
    """Give a pruning run without a steady peak the FIFO run's.

    A steady peak needs every job past its first epoch, and HyperBand stops
    trials after one, so its runs have none. Its search starts with the same K
    trials resident as FIFO, which keeps all of them to the end: the FIFO
    figure of the same experiment and compile slice is the upper bound, and the
    table notes say so.
    """
    if VRAM_FIELD not in groups.columns or "scheduler" not in groups.columns:
        return groups
    sched = groups["scheduler"].fillna("").str.lower()
    fifo = groups[(groups["executor"] == "ray") & sched.isin(["fifo", ""])]
    ref = fifo.groupby(["exp_id", "compile", "gpu_name"])[VRAM_FIELD].mean()
    missing = (groups["executor"] == "ray") & groups[VRAM_FIELD].isna()
    keys = zip(
        groups.loc[missing, "exp_id"],
        groups.loc[missing, "compile"],
        groups.loc[missing, "gpu_name"],
    )
    groups = groups.copy()
    groups.loc[missing, VRAM_FIELD] = [ref.get(k) for k in keys]
    return groups


@cache
def results() -> Results:
    groups_csv, individual_csv, _ = inputs()
    contents = _contents()
    return Results(
        _steady_from_fifo(pd.read_csv(io.BytesIO(contents[groups_csv]))),
        pd.read_csv(io.BytesIO(contents[individual_csv])),
    )


@cache
def main_runs() -> Results:
    """The runs on the main card, each executor at its fullest configuration.

    Every comparison except the ablation reads these. The fullest rung is kept
    so that a figure draws the configuration it is about rather than the mean
    of every rung the ablation left in the results.
    """
    raw = results()
    groups, _ = keep_fullest_features(filter_by_gpu(raw.groups, MAIN_GPU))
    # The jobs of exactly those groups, so a job from another card or another
    # rung cannot ride along whatever the filter above found to keep.
    individual = raw.individual[raw.individual["group_id"].isin(groups["group_id"])]
    return Results(groups, individual)
