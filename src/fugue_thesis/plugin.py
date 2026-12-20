"""Register the thesis's campaign into fugue.

Loaded by fugue through the ``fugue.plugins`` entry point (see
``pyproject.toml``), or by pointing ``$FUGUE_PLUGINS`` at this module. The
models and datasets are named by import path, so registering them imports no
torch: ``fugue list`` stays as cheap as without the plugin.
"""

from __future__ import annotations

from fugue.api import DATASETS, MODELS, Download, declare_downloads, register_experiment

from fugue_thesis.experiments import EXPERIMENTS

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

# What `fugue prefetch` fetches for Imagenette before its loader runs: fast.ai's
# tarball (341 663 724 bytes), kept only if its MD5 matches. The loader finds it
# on disk and only extracts it. The other datasets download through their own
# libraries (torchvision, HuggingFace), quickly enough to need nothing here.
declare_downloads(
    "imagenette",
    Download(
        "imagenette2-320.tgz",
        "3df6f0d01a2c9592104656642f5e78a3",
        ("https://s3.amazonaws.com/fast-ai-imageclas/imagenette2-320.tgz",),
    ),
)

for _exp_id, _config in EXPERIMENTS.items():
    register_experiment(_exp_id, _config)
