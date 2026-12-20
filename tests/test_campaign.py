"""Tests for fugue_thesis.gen.campaign: the campaign written down instead of imported.

These literals stand in for fugue's registries. Nothing fails loudly when one
drifts from what the runs recorded — a rung whose signature is off simply
selects no rows, and its bar disappears — so the values the CSV holds are
pinned here.
"""

from __future__ import annotations

import pytest

from fugue_thesis.gen import campaign
from fugue_thesis.gen.core.features import Declaration

#: ``(compile, features)`` per rung, as master_groups.csv recorded them.
RECORDED_LADDER = (
    (False, "vf:0,s:0,fl:0"),
    (False, "vf:1,s:0,fl:0"),
    (False, "vf:1,s:1,fl:0"),
    (False, "vf:1,s:1,fl:1"),
    (True, "vf:1,s:0,fl:0"),
    (True, "vf:1,s:0,fl:1"),
)


def test_the_ladder_selects_the_signatures_the_runs_recorded() -> None:
    """The ablation figure selects each rung by this exact string."""
    assert Declaration.of("ablation").configs == RECORDED_LADDER


def test_the_signature_lists_every_feature_in_declared_order() -> None:
    features = campaign.get_executor("unified_model").feature_set
    assert features is not None
    assert features.signature(features.values_for(())) == "vf:0,s:0,fl:0"
    every = tuple(f.name for f in features.features)
    assert features.signature(features.values_for(every)) == "vf:1,s:1,fl:1"


def test_the_baseline_is_the_sequential_executor() -> None:
    assert campaign.baseline_slug() == "seq"
    assert campaign.parallel_slugs() == ["mp", "ray", "unified_model"]


def test_only_ray_schedules_and_three_of_its_schedulers_prune() -> None:
    assert campaign.scheduled_slugs() == ["ray"]
    assert campaign.pruning_schedulers() == {"asha", "median", "hyperband"}


def test_the_baseline_s_gpu_metrics_are_sampled_per_job() -> None:
    assert campaign.group_metric_slugs() == {"mp", "ray", "unified_model"}


def test_hpo_is_the_only_scheduled_workload() -> None:
    assert campaign.scheduled_modes() == ("hpo",)
    assert campaign.unscheduled_modes() == ("ensemble", "cv", "multi_model")


def test_an_unknown_executor_raises_valueerror() -> None:
    with pytest.raises(ValueError, match="unknown executor"):
        campaign.get_executor("nope")


@pytest.mark.parametrize(
    ("exp_id", "k"),
    [("E01", 3), ("E06", 15), ("E07", 3), ("E12", 6), ("E15", 9), ("E16", 3)],
)
def test_the_group_size_is_what_the_campaign_ran(exp_id: str, k: int) -> None:
    assert campaign.job_count(campaign.CATALOGUE[exp_id]) == k


def test_a_mix_trains_one_pair_per_model() -> None:
    pairs = campaign.model_dataset_pairs(campaign.CATALOGUE["E16"])
    assert pairs == [
        ("lenet", "mnist"),
        ("resnet18", "cifar10"),
        ("resnet50", "cifar100"),
    ]
