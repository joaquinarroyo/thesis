"""Tests for fugue_thesis.gen.core.plotter.exp_sizes — where a run's size class comes from.

``size`` is recorded in master_groups.csv at run time. Deriving it from
``registry/experiments.json`` instead means editing an experiment silently
relabels every historical figure: the registry describes the present, the
results describe the past.
"""

from __future__ import annotations

import pandas as pd

from fugue_thesis.gen.core.plotter import exp_sizes


def test_prefers_the_recorded_size_over_the_registry() -> None:
    """E01 is 'medium' in the registry; a results file saying otherwise wins."""
    df = pd.DataFrame({"exp_id": ["E01", "E01"], "size": ["large", "large"]})
    assert exp_sizes(df).tolist() == ["large", "large"]


def test_falls_back_to_the_registry_without_the_column() -> None:
    """Results files written before `size` was a column must still plot."""
    df = pd.DataFrame({"exp_id": ["E01", "E03"]})
    sizes = exp_sizes(df).tolist()
    assert all(s in {"small", "medium", "large", "mixed", "?"} for s in sizes)


def test_fills_gaps_from_the_registry() -> None:
    df = pd.DataFrame({"exp_id": ["E01", "E01"], "size": ["large", None]})
    out = exp_sizes(df).tolist()
    assert out[0] == "large"
    assert out[1] not in (None, float("nan"))
