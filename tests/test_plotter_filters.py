"""Tests for keep_fullest_features: which ablation rung a comparison reads."""

from __future__ import annotations

import pandas as pd
import pytest

from fugue_thesis.gen.core.plotter import keep_fullest_features

# ── keep_fullest_features ────────────────────────────────────────────────────


def _swept() -> pd.DataFrame:
    """One executor with a sweep in the results, one without any features.

    The compile half deliberately lacks ``vf:1,s:1,fl:1``: under CUDA Graph
    capture the unified model turns its ambient streams off, so the fullest
    configuration that exists there is a different string. Resolving "fullest"
    against the declaration instead of the data would empty this half.
    """
    return pd.DataFrame(
        {
            "executor": ["seq", "seq", "unified_model", "unified_model"]
            + ["unified_model", "unified_model"],
            "compile": [False, True, False, False, True, True],
            "features": ["", "", "vf:0,s:0,fl:0", "vf:1,s:1,fl:1"]
            + ["vf:1,s:0,fl:0", "vf:1,s:0,fl:1"],
            "group_id": ["g1", "g2", "g3", "g4", "g5", "g6"],
            "T_group": [100.0, 90.0, 50.0, 20.0, 45.0, 18.0],
        }
    )


def test_keeps_the_fullest_configuration_per_compile_value() -> None:
    kept, _ = keep_fullest_features(_swept())
    signatures = set(kept[kept["executor"] == "unified_model"]["features"])
    assert signatures == {"vf:1,s:1,fl:1", "vf:1,s:0,fl:1"}


def test_rows_without_a_signature_pass_through() -> None:
    kept, _ = keep_fullest_features(_swept())
    assert len(kept[kept["executor"] == "seq"]) == 2


def test_frame_without_the_column_is_returned_unchanged() -> None:
    df = pd.DataFrame(
        {
            "executor": ["seq", "mp", "ray", "ray"],
            "compile": [False, True, False, True],
            "scheduler": ["", "", "asha", "fifo"],
        }
    )
    kept, _ = keep_fullest_features(df)
    assert len(kept) == len(df)


def test_individual_rows_of_dropped_groups_go_too() -> None:
    individual = pd.DataFrame({"group_id": ["g1", "g3", "g4"], "job": [1, 2, 3]})
    _, kept_individual = keep_fullest_features(_swept(), individual)
    assert kept_individual is not None
    assert set(kept_individual["group_id"]) == {"g1", "g4"}


def test_a_campaign_without_a_sweep_is_left_alone(
    capsys: pytest.CaptureFixture[str],
) -> None:
    df = _swept()
    single = df[df["features"].isin(["", "vf:1,s:1,fl:1", "vf:1,s:0,fl:1"])]
    kept, _ = keep_fullest_features(single)
    assert len(kept) == len(single)
    assert "[features]" not in capsys.readouterr().out


def test_ties_break_on_the_order_the_executor_declares() -> None:
    """Two configurations with the same number of flags on: the earlier feature
    wins, so the answer does not depend on how the strings sorted."""
    df = pd.DataFrame(
        {
            "executor": ["unified_model", "unified_model"],
            "compile": [False, False],
            "features": ["vf:1,s:1,fl:0", "vf:0,s:1,fl:1"],
            "group_id": ["g1", "g2"],
        }
    )
    kept, _ = keep_fullest_features(df)
    assert list(kept["features"]) == ["vf:1,s:1,fl:0"]
