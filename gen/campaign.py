"""The campaign the document reports, written down instead of imported.

Everything a figure needs to know about the benchmark that is not in the
results files: which executor is the baseline, which ones prune, what the
ablation ladder is, how each experiment was configured. fugue keeps all of
this in registries that describe what *can* run; the document only ever
describes what *did* run, and that campaign is closed. So it lives here as
literals, and this repository does not import the tool — the script that
used to copy renders over did, through ``sys.path``, and was removed for it.

The results themselves are read from a fugue checkout: ``runs/master_*.csv``
and ``registry/ram_profiles.json``. ``FUGUE_DIR`` names it; without it, the
nearest ``fugue/`` beside this repository or beside any directory above it,
which finds the workspace's checkout from a worktree under ``.claude/`` too.
"""

from __future__ import annotations

import math
import os
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent


def fugue_dir() -> Path:
    """The fugue checkout the results are read from."""
    if named := os.environ.get("FUGUE_DIR"):
        return Path(named)
    for parent in REPO_ROOT.parents:
        if (parent / "fugue" / "runs").is_dir():
            return parent / "fugue"
    raise FileNotFoundError(
        "no fugue checkout beside this repository: set FUGUE_DIR to one"
    )


class paths:  # noqa: N801 - stands in for the module it replaces
    @staticmethod
    def runs_dir() -> Path:
        return fugue_dir() / "runs"

    @staticmethod
    def profiles_dir() -> Path:
        return fugue_dir() / "registry"


# ── Devices ──────────────────────────────────────────────────────────────────

#: The card every comparison except the ablation ran on. Wall-clock across
#: cards is not comparable, so every other figure filters to this one.
MAIN_GPU = "Tesla T4"
#: The card the ablation ran on: the closest GCP has to the RTX 4090 of the
#: work it reproduces.
SWEEP_GPU = "NVIDIA L4"


# ── Executors ────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class Feature:
    name: str
    key: str


@dataclass(frozen=True)
class Rung:
    """One step of a sweep: which features are on, and whether it compiles."""

    label: str
    compile: bool
    enabled: tuple[str, ...]
    short: str = ""

    @property
    def name(self) -> str:
        return self.short or self.label.split(":")[0].strip()


@dataclass(frozen=True)
class Sweep:
    name: str
    help: str
    rungs: tuple[Rung, ...]


@dataclass(frozen=True)
class FeatureSet:
    features: tuple[Feature, ...] = ()
    sweeps: tuple[Sweep, ...] = ()

    def values_for(self, enabled: tuple[str, ...]) -> dict[str, bool]:
        return {f.name: f.name in enabled for f in self.features}

    def signature(self, values: dict[str, bool]) -> str:
        """What a run with these settings recorded in the ``features`` column."""
        return ",".join(f"{f.key}:{int(values[f.name])}" for f in self.features)


@dataclass(frozen=True)
class ExecutorSpec:
    slug: str
    label: str
    color: str
    marker: str
    baseline: bool = False
    group_gpu_metrics: bool = True
    supports_scheduler: bool = False
    feature_set: FeatureSet | None = None
    options: dict[str, Any] = field(default_factory=dict)

    def features(self) -> FeatureSet | None:
        return self.feature_set


_UNIFIED_FEATURES = FeatureSet(
    features=(
        Feature("vectorized_fwd", "vf"),
        Feature("streams", "s"),
        Feature("fused_loss", "fl"),
    ),
    sweeps=(
        Sweep(
            name="ablation",
            help="the six unified-model extension configs, one run each",
            rungs=(
                Rung("A: baseline (paper-equivalent)", False, (), "Baseline"),
                Rung("B: +vmap", False, ("vectorized_fwd",), "Vmap"),
                Rung("C: +streams", False, ("vectorized_fwd", "streams"), "Streams"),
                Rung(
                    "C+FL: +streams +fused_loss",
                    False,
                    ("vectorized_fwd", "streams", "fused_loss"),
                    "fl",
                ),
                Rung("D: +compile", True, ("vectorized_fwd",), "Compile"),
                Rung(
                    "D+FL: +compile +fused_loss",
                    True,
                    ("vectorized_fwd", "fused_loss"),
                    "fl",
                ),
            ),
        ),
    ),
)

_EXECUTORS = (
    ExecutorSpec(
        "seq", "Baseline", "#26456E", "o", baseline=True, group_gpu_metrics=False
    ),
    ExecutorSpec("mp", "MPS", "#55A868", "s"),
    ExecutorSpec(
        "ray",
        "Ray",
        "#BA4549",
        "^",
        supports_scheduler=True,
        options={
            "scheduler": {
                "fifo": "FIFO",
                "asha": "ASHA",
                "median": "Median",
                "hyperband": "HB",
            },
            "prunes": ["asha", "median", "hyperband"],
        },
    ),
    ExecutorSpec(
        "unified_model",
        "Modelo Unificado",
        "#F0A05A",
        "D",
        feature_set=_UNIFIED_FEATURES,
    ),
)
_BY_SLUG = {spec.slug: spec for spec in _EXECUTORS}


def executor_specs() -> list[ExecutorSpec]:
    return list(_EXECUTORS)


def get_executor(slug: str) -> ExecutorSpec:
    try:
        return _BY_SLUG[slug]
    except KeyError:
        raise ValueError(f"unknown executor {slug!r}") from None


def executor_slugs() -> list[str]:
    return [spec.slug for spec in _EXECUTORS]


def executor_labels() -> dict[str, str]:
    return {spec.slug: spec.label for spec in _EXECUTORS}


def executor_colors() -> dict[str, str]:
    return {spec.slug: spec.color for spec in _EXECUTORS}


def executor_markers() -> dict[str, str]:
    return {spec.slug: spec.marker for spec in _EXECUTORS}


def baseline_slug() -> str:
    return next(spec.slug for spec in _EXECUTORS if spec.baseline)


def parallel_slugs() -> list[str]:
    return [spec.slug for spec in _EXECUTORS if not spec.baseline]


def scheduled_slugs() -> list[str]:
    return [spec.slug for spec in _EXECUTORS if spec.supports_scheduler]


def pruning_schedulers() -> set[str]:
    return {
        scheduler for spec in _EXECUTORS for scheduler in spec.options.get("prunes", ())
    }


def group_metric_slugs() -> set[str]:
    return {spec.slug for spec in _EXECUTORS if spec.group_gpu_metrics}


def declared_sweeps(
    executors: list[str] | None = None,
) -> list[tuple[ExecutorSpec, Sweep]]:
    return [
        (spec, sweep)
        for spec in _EXECUTORS
        if executors is None or spec.slug in executors
        for sweep in (spec.feature_set.sweeps if spec.feature_set else ())
    ]


# ── Workloads ────────────────────────────────────────────────────────────────

_WORKLOADS = ("ensemble", "cv", "multi_model", "hpo")
_SCHEDULED = ("hpo",)


def workload_slugs() -> list[str]:
    return list(_WORKLOADS)


def scheduled_modes() -> tuple[str, ...]:
    return _SCHEDULED


def unscheduled_modes() -> tuple[str, ...]:
    return tuple(w for w in _WORKLOADS if w not in _SCHEDULED)


def job_count(cfg: dict[str, Any]) -> int:
    """How many jobs an experiment expands into."""
    kind = cfg.get("type")
    if kind == "ensemble":
        return int(cfg["committee_size"])
    if kind == "cv":
        return int(cfg["folds"])
    if kind == "hpo":
        return math.prod(len(v) for v in cfg["search_space"].values())
    if kind == "multi_model":
        return len(cfg.get("models") or [])
    return 0


def model_dataset_pairs(cfg: dict[str, Any]) -> list[tuple[Any, Any]]:
    """What an experiment trains: one pair, or one per model of a mix."""
    if cfg.get("type") == "multi_model":
        return [(m.get("name"), m.get("dataset")) for m in cfg.get("models") or []]
    return [(cfg.get("model"), cfg.get("dataset"))]


# ── Devices ──────────────────────────────────────────────────────────────────

_SUB_BRANDS = {"tesla", "geforce"}


def gpu_key_from_name(name: str) -> str:
    """Slug for a device name, as fugue namespaces ``ram_profiles.json``."""
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    tokens = [t for t in slug.split("-") if t and t not in _SUB_BRANDS]
    if not tokens:
        return "nvidia-unknown"
    if tokens[0] != "nvidia":
        tokens.insert(0, "nvidia")
    return "-".join(tokens)


def catalogue() -> dict[str, dict[str, Any]]:
    return CATALOGUE


# ── Experiments ──────────────────────────────────────────────────────────────

CATALOGUE: dict[str, dict[str, Any]] = {
    "E01": {
        "dataset": "cifar10",
        "model": "resnet18",
        "type": "ensemble",
        "size": "medium",
        "committee_size": 3,
        "batch_size": 128,
        "epochs": 10,
        "lr": 0.01,
        "optimizer": "sgd",
        "optimizer_kwargs": {"momentum": 0.9},
        "amp": True,
        "notes": "Liviano, committee chico",
    },
    "E02": {
        "dataset": "cifar10",
        "model": "resnet18",
        "type": "ensemble",
        "size": "medium",
        "committee_size": 7,
        "batch_size": 128,
        "epochs": 10,
        "lr": 0.01,
        "optimizer": "sgd",
        "optimizer_kwargs": {"momentum": 0.9},
        "amp": True,
        "notes": "Liviano, committee grande",
    },
    "E03": {
        "dataset": "cifar100",
        "model": "resnet50",
        "type": "ensemble",
        "size": "large",
        "committee_size": 2,
        "batch_size": 64,
        "epochs": 15,
        "lr": 0.01,
        "optimizer": "sgd",
        "optimizer_kwargs": {"momentum": 0.9},
        "amp": True,
        "notes": "Medio, VRAM tight con N=2",
    },
    "E04": {
        "dataset": "cifar100",
        "model": "resnet50",
        "type": "ensemble",
        "size": "large",
        "committee_size": 5,
        "batch_size": 64,
        "epochs": 15,
        "lr": 0.01,
        "optimizer": "sgd",
        "optimizer_kwargs": {"momentum": 0.9},
        "amp": True,
        "notes": "Medio, saturacion VRAM con N=5",
    },
    "E05": {
        "dataset": "cal_housing",
        "model": "mlp",
        "type": "ensemble",
        "size": "small",
        "committee_size": 5,
        "batch_size": 256,
        "epochs": 20,
        "lr": 0.001,
        "optimizer": "adam",
        "task": "regression",
        "amp": False,
        "notes": "Minimo, overhead scheduling",
    },
    "E06": {
        "dataset": "cal_housing",
        "model": "mlp",
        "type": "ensemble",
        "size": "small",
        "committee_size": 15,
        "batch_size": 256,
        "epochs": 20,
        "lr": 0.001,
        "optimizer": "adam",
        "task": "regression",
        "amp": False,
        "notes": "Minimo, concurrencias extremas",
    },
    "E07": {
        "dataset": "cifar10",
        "model": "mobilenet_v3_small",
        "type": "cv",
        "size": "small",
        "folds": 3,
        "batch_size": 256,
        "epochs": 5,
        "lr": 0.001,
        "amp": True,
        "notes": "Lightweight, fast cross-validation, highly parallelizable",
    },
    "E08": {
        "dataset": "cifar100",
        "model": "resnet18",
        "type": "cv",
        "size": "medium",
        "folds": 3,
        "batch_size": 128,
        "epochs": 5,
        "lr": 0.001,
        "amp": True,
        "notes": "More realistic CV (more classes)",
    },
    "E09": {
        "dataset": "cifar100",
        "model": "mobilenet_v3_small",
        "type": "cv",
        "size": "small",
        "folds": 5,
        "batch_size": 64,
        "epochs": 8,
        "lr": 0.001,
        "amp": True,
        "notes": "5-fold CV: lightweight model (2.5M) + bs=64 to saturate GPU, "
        "folds independent",
    },
    "E10": {
        "dataset": "cifar10",
        "model": "resnet18",
        "type": "cv",
        "size": "medium",
        "folds": 5,
        "batch_size": 32,
        "epochs": 8,
        "lr": 0.001,
        "amp": True,
        "notes": "5-fold CV: ResNet18 + bs=32 → GPU util ~25%, folds independent",
    },
    "E11": {
        "dataset": "cifar100",
        "model": "resnet50",
        "type": "cv",
        "size": "large",
        "folds": 5,
        "batch_size": 16,
        "epochs": 5,
        "lr": 0.001,
        "amp": True,
        "notes": "5-fold CV: large model but bs=16 → reduces per-job utilization, "
        "5 folds fit in 15GB",
    },
    "E12": {
        "dataset": "cifar10",
        "model": "resnet18",
        "type": "hpo",
        "size": "medium",
        "search_space": {
            "lr": [0.0001, 0.0003, 0.001],
            "batch_size": [64, 128],
            "epochs": [5],
        },
        "amp": True,
        "notes": "Pipeline-bound HPO, medium ResNet18 (6 trials = 3x2x1)",
    },
    "E13": {
        "dataset": "cifar10",
        "model": "resnet50",
        "type": "hpo",
        "size": "large",
        "search_space": {
            "lr": [0.0001, 0.0003, 0.001],
            "batch_size": [32, 64],
            "epochs": [5],
        },
        "amp": True,
        "notes": "Heavy HPO, ResNet50 + small batch to stress GPU (6 trials = 3x2x1)",
    },
    "E14": {
        "dataset": "cifar10",
        "model": "simplecnn",
        "type": "hpo",
        "size": "small",
        "search_space": {
            "lr": [0.0001, 0.0005, 0.001, 0.003],
            "batch_size": [32, 64],
            "epochs": [10],
        },
        "amp": True,
        "notes": "HPO minimal SimpleCNN model, many cheap trials (8 trials = 4x2x1)",
    },
    "E15": {
        "dataset": "cifar100",
        "model": "mobilenet_v3_small",
        "type": "hpo",
        "size": "small",
        "search_space": {
            "lr": [0.0001, 0.0003, 0.001],
            "batch_size": [32, 64, 128],
            "epochs": [10],
        },
        "amp": True,
        "notes": "HPO lightweight MobileNet + long epochs, amortizes overhead (9 "
        "trials = 3x3x1)",
    },
    "E16": {
        "type": "multi_model",
        "size": "mixed",
        "scheduler": "priority",
        "models": [
            {
                "name": "lenet",
                "dataset": "mnist",
                "batch_size": 256,
                "epochs": 20,
                "lr": 0.01,
                "optimizer": "sgd",
                "optimizer_kwargs": {"momentum": 0.9},
                "priority": 1,
            },
            {
                "name": "resnet18",
                "dataset": "cifar10",
                "batch_size": 128,
                "epochs": 100,
                "lr": 0.001,
                "optimizer": "sgd",
                "optimizer_kwargs": {"momentum": 0.9},
                "priority": 2,
            },
            {
                "name": "resnet50",
                "dataset": "cifar100",
                "batch_size": 64,
                "epochs": 120,
                "lr": 0.002,
                "optimizer": "sgd",
                "optimizer_kwargs": {"momentum": 0.9},
                "priority": 3,
            },
        ],
        "amp": True,
        "notes": "Group A of the UnifiedNN paper (Taki et al. 2024). "
        "Heterogeneous multi-model workload: LeNet/MNIST (20 ep) + "
        "ResNet18/CIFAR-10 (100 ep) + ResNet50/CIFAR-100 (120 ep). The "
        "paper's exact hyperparameters (Table 2). Needs a GPU with >= "
        "16GB; an A100 for wall-clock comparable to the paper.",
    },
    "E17": {
        "type": "multi_model",
        "size": "mixed",
        "scheduler": "priority",
        "models": [
            {
                "name": "transformer",
                "dataset": "wikitext",
                "batch_size": 10,
                "epochs": 10,
                "lr": 5.0,
                "optimizer": "sgd",
                "optimizer_kwargs": {"momentum": 0.9},
                "task": "language_modeling",
                "priority": 1,
            },
            {
                "name": "xlm_roberta",
                "dataset": "sst2",
                "batch_size": 16,
                "epochs": 5,
                "lr": 1e-05,
                "optimizer": "adam",
                "optimizer_kwargs": {},
                "task": "classification",
                "priority": 1,
            },
            {
                "name": "vgg16_cbam",
                "dataset": "imagenette",
                "batch_size": 64,
                "epochs": 10,
                "lr": 0.002,
                "optimizer": "sgd",
                "optimizer_kwargs": {"momentum": 0.9},
                "task": "classification",
                "priority": 2,
            },
        ],
        "amp": True,
        "notes": "Group B of the UnifiedNN paper. Heavy heterogeneous NLP+CV "
        "workload: Transformer/WikiText + XLM-RoBERTa/SST-2 + "
        "VGG16+CBAM/Imagenette. The paper's hyperparameters (Table 2). "
        "REQUIRES a GPU with >= 24 GB VRAM (XLM-RoBERTa is ~278M "
        "params). NOT feasible on a T4. The VRAM/RAM profiles in "
        "ram_profiles.json are PLACEHOLDERS: re-profile on an A100 "
        "before running E17.",
    },
}
