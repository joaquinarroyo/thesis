"""Register the thesis's campaign into fugue.

Loaded by fugue through the ``fugue.plugins`` entry point (see
``pyproject.toml``), or by pointing ``$FUGUE_PLUGINS`` at this module. The
models and datasets are named by import path, so registering them imports no
torch: ``fugue list`` stays as cheap as without the plugin.
"""

from __future__ import annotations

from fugue.helpers.experiments import register_experiment
from fugue.helpers.registries import DATASETS, MODELS

from fugue_thesis.catalogue import EXPERIMENTS

for _name in (
    "lenet",
    "mobilenet_v3_small",
    "transformer",
    "xlm_roberta",
    "vgg16_cbam",
):
    MODELS.register(_name, f"fugue_thesis.models:build_{_name}")

for _name in ("cal_housing", "wikitext", "sst2", "imagenette", "flowers102"):
    DATASETS.register(_name, f"fugue_thesis.datasets:load_{_name}")

for _exp_id, _config in EXPERIMENTS.items():
    register_experiment(_exp_id, _config)
