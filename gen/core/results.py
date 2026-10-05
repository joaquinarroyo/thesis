"""The results every figure and table is drawn from, read once per process."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass
from functools import cache
from pathlib import Path

import pandas as pd

from gen.campaign import paths
from gen.core.plotter import load_data
from gen.core.sizes import set_campaign


@dataclass(frozen=True)
class Results:
    groups: pd.DataFrame
    individual: pd.DataFrame


def inputs() -> tuple[Path, ...]:
    """The files a render reads. Their hash is what ``gen promote`` records."""
    return (
        paths.runs_dir() / "master_groups.csv",
        paths.runs_dir() / "master_individual.csv",
        paths.profiles_dir() / "ram_profiles.json",
    )


@cache
def fingerprint() -> str:
    """A short hash over every input, so two renders can say whether they agree."""
    digest = hashlib.sha256()
    for path in inputs():
        digest.update(path.name.encode())
        digest.update(path.read_bytes())
    return digest.hexdigest()[:16]


@cache
def results() -> Results:
    groups, individual = load_data(paths.runs_dir())
    # The size classes are read off these results, so a figure that labels a
    # class describes the campaign it is drawing.
    set_campaign(groups)
    return Results(groups, individual)
