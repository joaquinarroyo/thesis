"""Every generator, in the order ``gen preview`` runs them.

Listed rather than discovered: a module that is not here is not drawn, and the
list is what ``gen check`` holds the document's references against.
"""

from __future__ import annotations

from gen.artifacts import Generator
from gen.plots import (
    ablation as ablation_plot,
)
from gen.plots import (
    compile_effect,
    energy_efficiency,
    energy_vs_vram,
    gpu_util,
    laws,
    memory_law,
    power_time,
    quality,
    speedup,
    util_vs_time,
    vram_peak,
    vram_profile,
)
from gen.tables import (
    ablation as ablation_table,
)
from gen.tables import (
    exponents,
    integral,
    per_experiment,
    pruning_cost,
    summary,
    thresholds,
)
from gen.tables import (
    memory_law as memory_law_table,
)

GENERATORS: tuple[Generator, ...] = (
    speedup,
    energy_efficiency,
    vram_peak,
    gpu_util,
    util_vs_time,
    energy_vs_vram,
    laws,
    memory_law,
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
    """``plots.speedup`` for ``gen.plots.speedup``."""
    return gen.__name__.removeprefix("gen.")
