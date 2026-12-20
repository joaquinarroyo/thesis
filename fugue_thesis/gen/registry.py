"""Every generator, in the order ``gen preview`` runs them.

Listed rather than discovered: a module that is not here is not drawn, and the
list is what ``gen check`` holds the document's references against.
"""

from __future__ import annotations

from fugue_thesis.gen.artifacts import Generator
from fugue_thesis.gen.plots import (
    ablation as ablation_plot,
)
from fugue_thesis.gen.plots import (
    compile_effect,
    energy_efficiency,
    gpu_util,
    laws,
    power_time,
    quality,
    speedup,
    util_vs_time,
    vram_peak,
    vram_profile,
)
from fugue_thesis.gen.tables import (
    ablation as ablation_table,
)
from fugue_thesis.gen.tables import (
    exponents,
    integral,
    per_experiment,
    pruning_cost,
    summary,
    thresholds,
)
from fugue_thesis.gen.tables import (
    memory_law as memory_law_table,
)

GENERATORS: tuple[Generator, ...] = (
    speedup,
    energy_efficiency,
    vram_peak,
    gpu_util,
    util_vs_time,
    laws,
    power_time,
    vram_profile,
    quality,
    compile_effect,
    ablation_plot,
    summary,
    per_experiment,
    pruning_cost,
    integral,
    ablation_table,
    thresholds,
    exponents,
    memory_law_table,
)


#: What the document includes that nothing generates.
HAND_MADE = frozenset({"logo-unr"})


def short_name(gen: Generator) -> str:
    """``plots.speedup`` for ``fugue_thesis.gen.plots.speedup``."""
    return gen.__name__.removeprefix("fugue_thesis.gen.")
