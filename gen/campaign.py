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


def runs_dir() -> Path:
    return fugue_dir() / "runs"


def profiles_dir() -> Path:
    return fugue_dir() / "registry"


# ── Devices ──────────────────────────────────────────────────────────────────

#: The card every comparison except the ablation ran on. Wall-clock across
#: cards is not comparable, so every other figure filters to this one.
MAIN_GPU = "Tesla T4"
#: The card the ablation ran on: the closest GCP has to the RTX 4090 of the
#: work it reproduces.
SWEEP_GPU = "NVIDIA L4"


# ── Colours ──────────────────────────────────────────────────────────────────

#: The document's palette, written once in ``paper/colors.tex`` and read from
#: there: the TikZ diagrams and these figures take the same colours, and a
#: colour changed in that file changes in both. Only the two forms that file
#: uses are understood — ``\definecolor{name}{HTML}{RRGGBB}`` and a plain
#: ``\colorlet{alias}{name}`` — which is all a figure needs to look up.
COLOURS_TEX = REPO_ROOT / "paper" / "colors.tex"


def _read_palette(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    palette = {
        name: f"#{rgb.upper()}"
        for name, rgb in re.findall(
            r"\\definecolor\{([^}]+)\}\{HTML\}\{([0-9A-Fa-f]{6})\}", text
        )
    }
    for alias, name in re.findall(r"\\colorlet\{([^}]+)\}\{([A-Za-z_]+)\}", text):
        if name in palette:
            palette[alias] = palette[name]
    return palette


_PALETTE = _read_palette(COLOURS_TEX)


def document_colour(name: str) -> str:
    """A colour of ``paper/colors.tex``, by the name the document gives it."""
    try:
        return _PALETTE[name]
    except KeyError:
        raise ValueError(f"{name!r} is not a plain colour of {COLOURS_TEX}") from None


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
        "seq",
        "Baseline",
        document_colour("strategyseq"),
        "o",
        baseline=True,
        group_gpu_metrics=False,
    ),
    ExecutorSpec("mp", "MPS", document_colour("strategymp"), "s"),
    ExecutorSpec(
        "ray",
        "Ray",
        document_colour("strategyray"),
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
        document_colour("strategyunified_model"),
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


def declared_sweeps() -> list[tuple[ExecutorSpec, Sweep]]:
    return [
        (spec, sweep)
        for spec in _EXECUTORS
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


# ── Experiments ──────────────────────────────────────────────────────────────

#: Each experiment as the campaign configured it, reduced to what a figure or a
#: table reads: what it trains, what kind of workload it is, and how many jobs
#: it expands into. Batch sizes, learning rates and the rest stay in fugue.
CATALOGUE: dict[str, dict[str, Any]] = {
    "E01": {
        "type": "ensemble",
        "size": "medium",
        "model": "resnet18",
        "dataset": "cifar10",
        "committee_size": 3,
    },
    "E02": {
        "type": "ensemble",
        "size": "medium",
        "model": "resnet18",
        "dataset": "cifar10",
        "committee_size": 7,
    },
    "E03": {
        "type": "ensemble",
        "size": "large",
        "model": "resnet50",
        "dataset": "cifar100",
        "committee_size": 2,
    },
    "E04": {
        "type": "ensemble",
        "size": "large",
        "model": "resnet50",
        "dataset": "cifar100",
        "committee_size": 5,
    },
    "E05": {
        "type": "ensemble",
        "size": "small",
        "model": "mlp",
        "dataset": "cal_housing",
        "task": "regression",
        "committee_size": 5,
    },
    "E06": {
        "type": "ensemble",
        "size": "small",
        "model": "mlp",
        "dataset": "cal_housing",
        "task": "regression",
        "committee_size": 15,
    },
    "E07": {
        "type": "cv",
        "size": "small",
        "model": "mobilenet_v3_small",
        "dataset": "cifar10",
        "folds": 3,
    },
    "E08": {
        "type": "cv",
        "size": "medium",
        "model": "resnet18",
        "dataset": "cifar100",
        "folds": 3,
    },
    "E09": {
        "type": "cv",
        "size": "small",
        "model": "mobilenet_v3_small",
        "dataset": "cifar100",
        "folds": 5,
    },
    "E10": {
        "type": "cv",
        "size": "medium",
        "model": "resnet18",
        "dataset": "cifar10",
        "folds": 5,
    },
    "E11": {
        "type": "cv",
        "size": "large",
        "model": "resnet50",
        "dataset": "cifar100",
        "folds": 5,
    },
    "E12": {
        "type": "hpo",
        "size": "medium",
        "model": "resnet18",
        "dataset": "cifar10",
        "search_space": {
            "lr": [0.0001, 0.0003, 0.001],
            "batch_size": [64, 128],
            "epochs": [5],
        },
    },
    "E13": {
        "type": "hpo",
        "size": "large",
        "model": "resnet50",
        "dataset": "cifar10",
        "search_space": {
            "lr": [0.0001, 0.0003, 0.001],
            "batch_size": [32, 64],
            "epochs": [5],
        },
    },
    "E14": {
        "type": "hpo",
        "size": "small",
        "model": "simplecnn",
        "dataset": "cifar10",
        "search_space": {
            "lr": [0.0001, 0.0005, 0.001, 0.003],
            "batch_size": [32, 64],
            "epochs": [10],
        },
    },
    "E15": {
        "type": "hpo",
        "size": "small",
        "model": "mobilenet_v3_small",
        "dataset": "cifar100",
        "search_space": {
            "lr": [0.0001, 0.0003, 0.001],
            "batch_size": [32, 64, 128],
            "epochs": [10],
        },
    },
    "E16": {
        "type": "multi_model",
        "size": "mixed",
        "models": [
            {"name": "lenet", "dataset": "mnist"},
            {"name": "resnet18", "dataset": "cifar10"},
            {"name": "resnet50", "dataset": "cifar100"},
        ],
    },
    "E17": {
        "type": "multi_model",
        "size": "mixed",
        "models": [
            {"name": "transformer", "dataset": "wikitext", "task": "language_modeling"},
            {"name": "xlm_roberta", "dataset": "sst2", "task": "classification"},
            {"name": "vgg16_cbam", "dataset": "imagenette", "task": "classification"},
        ],
    },
}
