"""The campaign the document reports, written down instead of imported.

Everything a figure needs to know about the benchmark that is not in the
results files: which executor is the baseline, which ones prune, what the
ablation ladder is, how each experiment was configured. fugue keeps all of
this in registries that describe what *can* run; the document only ever
describes what *did* run, and that campaign is closed. So it lives here as
literals, and this repository does not import the tool.

The experiments and the ablation come from ``fugue_thesis.experiments``: pure
data, the same the plugin registers into fugue, read here without importing
fugue or torch. The results are the master CSVs in ``data/``, versioned here,
so a render reads nothing outside this repository.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from fugue_thesis.experiments import ABLATION, EXPERIMENTS

#: ``src/``: the code, the results it reads and the figures it writes. The
#: document lives beside it, under the repository root.
SRC_DIR = Path(__file__).resolve().parent.parent
REPO_ROOT = SRC_DIR.parent


#: The results a render reads: the campaign's CSVs, versioned here. fugue no
#: longer keeps results. See ``data/README.md``.
DATA_DIR = SRC_DIR / "data"


# ── Devices ──────────────────────────────────────────────────────────────────

#: The card every comparison except the ablation ran on. Wall-clock across
#: cards is not comparable, so every other figure filters to this one.
MAIN_GPU = "Tesla T4"
#: The card the ablation ran on: the closest GCP has to the RTX 4090 of the
#: work it reproduces.
SWEEP_GPU = "NVIDIA L4"


# ── Colours ──────────────────────────────────────────────────────────────────

#: The document's palette, written once in ``document/colors.tex`` and read from
#: there: the TikZ diagrams and these figures take the same colours, and a
#: colour changed in that file changes in both. Only the two forms that file
#: uses are understood — ``\definecolor{name}{HTML}{RRGGBB}`` and a plain
#: ``\colorlet{alias}{name}`` — which is all a figure needs to look up.
COLOURS_TEX = REPO_ROOT / "document" / "colors.tex"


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
    """A colour of ``document/colors.tex``, by the name the document gives it."""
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


_UNIFIED_FEATURE_LIST = (
    Feature("vectorized_fwd", "vf"),
    Feature("streams", "s"),
    Feature("fused_loss", "fl"),
)


def _rung(step: dict[str, Any]) -> Rung:
    """One step of the ablation, from its ``--features`` value."""
    by_key = {f.key: f.name for f in _UNIFIED_FEATURE_LIST}
    on = dict(token.split(":") for token in step["features"].split(","))
    enabled = tuple(by_key[k] for k in by_key if on.get(k) == "1")
    return Rung(step["label"], step["compile"], enabled, step["short"])


_UNIFIED_FEATURES = FeatureSet(
    features=_UNIFIED_FEATURE_LIST,
    sweeps=(
        Sweep(
            name="ablation",
            help="the six unified-model extension configs, one run each",
            rungs=tuple(_rung(step) for step in ABLATION),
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


# ── Experiments ──────────────────────────────────────────────────────────────

#: The keys of an experiment a figure or a table reads: what it trains and for
#: which task, what kind of workload it is, how many jobs it expands into, and
#: its size class.
#: Batch sizes, learning rates and the rest are in the full definition.
_READ_KEYS = (
    "type",
    "size",
    "model",
    "dataset",
    "task",
    "committee_size",
    "folds",
    "search_space",
)


def _as_read(cfg: dict[str, Any]) -> dict[str, Any]:
    """An experiment as the figures read it: its ``record`` fields (``size``)
    beside the keys above, and each model of a mix reduced to what it trains."""
    flat = {**cfg, **(cfg.get("record") or {})}
    read = {k: flat[k] for k in _READ_KEYS if k in flat}
    if "models" in cfg:
        read["models"] = [
            {k: m[k] for k in ("name", "dataset", "task") if k in m}
            for m in cfg["models"]
        ]
    return read


#: Each experiment as the campaign configured it, reduced to what a figure or a
#: table reads. The definitions themselves live in ``fugue_thesis.experiments``,
#: the same data the plugin registers into fugue, so there is one copy.
CATALOGUE: dict[str, dict[str, Any]] = {
    exp_id: _as_read(cfg) for exp_id, cfg in EXPERIMENTS.items()
}
