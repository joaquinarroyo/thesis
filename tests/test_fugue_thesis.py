"""Tests for fugue_thesis.catalogue: the campaign as data, read by gen and fugue.

The plugin half (``fugue_thesis.plugin``) needs fugue and torch and is
exercised in ``test_plugin_with_fugue.py``; what is pinned here is that the data
stays importable without them and agrees with the rows in ``fugue_thesis/data/``.
"""

from __future__ import annotations

import csv
import subprocess
import sys
from pathlib import Path

from fugue_thesis.catalogue import ABLATION, EXPERIMENTS
from fugue_thesis.gen import campaign

DATA = Path(__file__).resolve().parent.parent / "fugue_thesis" / "data"


def test_gen_reads_the_catalogue_without_fugue_or_torch() -> None:
    """``gen`` runs where neither is installed; importing it must not pull them."""
    probe = (
        "import sys, fugue_thesis.gen.campaign; "
        "print(sorted(m for m in ('fugue', 'torch') if m in sys.modules))"
    )
    out = subprocess.run(
        [sys.executable, "-c", probe], capture_output=True, text=True, check=True
    )
    assert out.stdout.strip() == "[]"


def test_every_recorded_size_is_the_one_the_catalogue_declares() -> None:
    """``size`` reaches the CSV through ``record``: the two must agree."""
    with (DATA / "master_groups.csv").open(newline="") as fh:
        recorded = {(row["exp_id"], row["size"]) for row in csv.DictReader(fh)}
    declared = {(eid, cfg["record"]["size"]) for eid, cfg in EXPERIMENTS.items()}
    assert recorded <= declared
    assert {eid for eid, _ in recorded} == set(EXPERIMENTS)


def test_gen_catalogue_is_derived_from_the_plugin_data() -> None:
    """One copy: what gen reads is the plugin's definition, reduced."""
    assert campaign.CATALOGUE.keys() == EXPERIMENTS.keys()
    for eid, cfg in EXPERIMENTS.items():
        assert campaign.CATALOGUE[eid]["size"] == cfg["record"]["size"]
        assert campaign.CATALOGUE[eid]["type"] == cfg["type"]


def test_the_ladder_comes_from_the_ablation_data() -> None:
    ladder = next(s for _, s in campaign.declared_sweeps() if s.name == "ablation")
    assert [r.label for r in ladder.rungs] == [step["label"] for step in ABLATION]
