"""The results every figure and table is drawn from, read once per process."""

from __future__ import annotations

import hashlib
import io
from dataclasses import dataclass
from functools import cache
from pathlib import Path

import pandas as pd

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
    package = Path(__file__).resolve().parent.parent
    for source in sorted(package.rglob("*.py")):
        digest.update(str(source.relative_to(package)).encode())
        digest.update(source.read_bytes())
    return digest.hexdigest()[:16]


@cache
def results() -> Results:
    groups_csv, individual_csv, _ = inputs()
    contents = _contents()
    return Results(
        pd.read_csv(io.BytesIO(contents[groups_csv])),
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
