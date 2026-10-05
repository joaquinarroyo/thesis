"""Every string the figures and tables print, in the document's language.

``tt`` is for LaTeX tables and ``pt`` for matplotlib figures: the two escape
differently, so a string the two share is written twice.
"""

from __future__ import annotations

# ── Table strings (LaTeX) ─────────────────────────────────────────────────────

_TABLE: dict[str, str] = {
    "babel_lang": "spanish",
    # Size group labels. The VRAM per job is not written here: it is
    # measured, and figs.sizes reads it out of the profiles.
    "size_small": r"Modelos peque\~{n}os",
    "size_medium": r"Modelos medianos",
    "size_large": r"Modelos grandes",
    "size_mixed": r"Modelos mixtos",
    # A multi-model experiment names its shape: it has no single
    # model or dataset, so these fill the three identity columns.
    "multi_model": "Multi-modelo",
    "multi_dataset": "Multi",
    # Column headers
    "col_exp": "Exp.",
    "col_model": "Modelo",
    "col_dataset": "Dataset",
    "col_type": "Tipo",
    "col_size": "Tam.",
    "col_compile": "Compilado",
    "compile_no_mark": r"$\times$",
    "compile_yes_mark": r"$\checkmark$",
    "col_n": "$K$",
    "col_executor": "Estrategia",
    "col_time": "Tiempo",
    "col_eff": "Ef.",
    "col_thr": "Thr.",
    "unit_thr": r"(m/s)",
    # The unit rides in the header, next to the column it qualifies, the way
    # ``Tiempo\,(s)`` does. Samples over joules, not joules: the column is a
    # rate, and ``(J)`` would name the denominator as if it were the value.
    "unit_eff": r"(m/J)",
    # Compile labels
    "compile_yes": r"con compilaci\'{o}n de modelos",
    "compile_no": r"sin compilaci\'{o}n de modelos",
    # Merged table column-group headers (one row per executor; sin/con compile blocks)
    "header_no_compile": r"Sin \texttt{torch.compile}",
    "header_with_compile": r"Con \texttt{torch.compile}",
    # Caption templates for merged tables (with and without torch.compile in one table)
    "caption_base_merged": r"Comparaci\'{{o}}n de {exec_names} contra el \emph{{baseline}} secuencial"
    r" en experimentos de conjunto (\emph{{ensemble}}) y validaci\'{{o}}n cruzada (CV),"
    r" con y sin \texttt{{torch.compile}}.",
    "caption_hpo_merged": r"Comparaci\'{{o}}n de {exec_names} contra el \emph{{baseline}} secuencial"
    r" en experimentos HPO, con y sin \texttt{{torch.compile}}.{ray_note}",
    "caption_ray_note": "\n  En Ray se distingue por \\emph{trial scheduler}.",
    # Legend lines
    "legend_n": r"\textbf{$K$}: n\'{u}mero de \emph{jobs} del grupo.",
    "legend_t": r"\quad\textbf{Tiempo}\,(s): del grupo completo.",
    "legend_u": r"\quad\textbf{$U$}\,(\%): utilizaci\'{o}n media del dispositivo.",
    "legend_eff": r"\quad\textbf{Ef.}\,(m/J): muestras procesadas sobre energ\'{i}a consumida.",
    "legend_spd": r"\quad\textbf{Spd}\,$=T_{\text{base}}/T_{\text{ejec}}$, con"
    r" $T_{\text{base}}$ el secuencial \textbf{sin} compilar en las dos filas, de"
    r" modo que un n\'{u}mero mayor siempre es menos tiempo."
    r"\quad Resaltada, la de menor tiempo del experimento.",
    "legend_vram": r"\quad\textbf{VRAM}\,(GB): pico de memoria de v\'{i}deo del grupo.",
    "legend_n_hpo": r"\textbf{$K$}: n\'{u}mero de \emph{trials} HPO."
    r"\quad\textbf{Thr.}\,(m/s): miles de muestras por segundo.",
    # Series notes (HPO legend)
    "series_mp": r"\quad\textbf{MPS}: \emph{scheduler} na\"{i}ve.",
    "series_fifo": r"\quad\textbf{FIFO}: \emph{First In First Out}, sin poda.",
    "series_asha": r"\quad\textbf{ASHA}: \emph{Asynchronous Successive Halving}.",
    "series_median": r"\quad\textbf{Median}: parada por mediana.",
    "series_hyperband": r"\quad\textbf{HB}: Hyperband.",
    # Conjunction used in caption phrases ("MPS y Ray")
    "and_connector": "y",
    # Feature-sweep table strings. The caption is a template: the executor
    # that declares the sweep, how many experiments were swept, and the
    # families that turned up, rather than six ids and three families that
    # a second campaign would not have.
    "col_config": "Configuración",
    "caption_sweep": r"Barrido de configuraciones del {executor} en {n} experimentos,"
    r" agrupados en {groups}."
    r" Cada nodo del \'arbol activa su extensi\'on sobre las del nodo padre"
    r" (configuraciones incrementales).",
    # ``{rung}`` is substituted textually (see ``gen_features._spd_legend``):
    # every other brace here is LaTeX's, so ``format`` cannot be used. It
    # names the rung the speedup is measured against, which is the sweep's
    # first one and not the word "Baseline".
    "legend_spd_base": r"\quad\textbf{Spd}\,$=T_{\text{{rung}}}/T_{\text{config}}$: \emph{speedup} relativo al tiempo de la configuraci\'on \emph{{rung}}.",
    # What an experiment's jobs have in common, which is the axis the
    # sweep figures group by. Derived from the workload, not from a list
    # of ids, so they are not the ablation's strings any more.
    "family_heterogeneous": "Heterogéneos",
    "family_struct_homog": "Homogéneos estructurales",
    "family_pure_homog": "Homogéneos puros",
    "family_other": "Otros",
    # Aggregate tables, one per dimension. The workload names themselves
    # are plot strings (``pt``), because the facet titles need them too and
    # one spelling is enough.
    "col_all": "Todos",
    "caption_summary_speedup": r"\emph{Speedup} agregado por estrategia:"
    r" media geom\'{e}trica sobre los quince experimentos y sobre cada tipo"
    r" de carga.",
    "caption_summary_energy": r"Energ\'{i}a consumida por estrategia, relativa"
    r" al \emph{baseline} secuencial sin compilar: media geom\'{e}trica sobre"
    r" los quince experimentos y sobre cada tipo de carga.",
    "caption_summary_vram": r"Pico de VRAM por estrategia, relativo al"
    r" \emph{baseline} secuencial sin compilar: media geom\'{e}trica sobre los"
    r" quince experimentos y sobre cada tipo de carga.",
    "caption_summary_util": r"Utilizaci\'{o}n media de GPU por estrategia:"
    r" mediana sobre los quince experimentos y sobre cada tipo de carga.",
    "legend_summary_speedup": r"Media geom\'{e}trica del \emph{speedup} contra"
    r" el \emph{baseline} secuencial \textbf{sin} compilar. Mayor es mejor;"
    r" resaltado el mejor de cada columna.",
    "legend_summary_energy": r"Media geom\'{e}trica de la energ\'{i}a consumida"
    r" sobre la del \emph{baseline} secuencial \textbf{sin} compilar."
    r" \textbf{Menor es mejor}; resaltado el mejor de cada columna.",
    "legend_summary_vram": r"Media geom\'{e}trica del pico de VRAM sobre el del"
    r" \emph{baseline} secuencial \textbf{sin} compilar. \textbf{Menor es"
    r" mejor}; resaltado el mejor de cada columna.",
    "legend_summary_util": r"Mediana de la utilizaci\'{o}n media del"
    r" dispositivo. Sin resaltado: la utilizaci\'{o}n no ordena"
    r" estrategias, de modo que ninguna columna tiene una mejor.",
    "legend_ray_rows": r"Ray aparece dos veces: bajo FIFO, la \'{u}nica fila"
    r" comparable a igual trabajo, y bajo el planificador m\'{a}s r\'{a}pido"
    r" de cada experimento, que poda y por lo tanto no lo es.",
    # Pruning-cost table
    "caption_pruning": r"Costo en calidad de podar, comparado entre los"
    r" planificadores de Ray: \emph{accuracy} de la mejor"
    r" configuraci\'{o}n hallada.",
    "legend_pruning": r"Absoluta (\%) para FIFO, y en puntos porcentuales"
    r" contra FIFO para el resto. Es una comparaci\'{o}n interna a Ray, la"
    r" \'{u}nica donde todo lo dem\'{a}s queda fijo, y por eso no entra en el"
    r" an\'{a}lisis de invariancia, que exige igual trabajo. Sin"
    r" \texttt{torch.compile}.",
    # Integral (synthesis) table
    "col_integral_energy": "Energ.",
    "integral_row_mp": "MPS",
    "integral_row_ray_fifo": "Ray (FIFO)",
    "integral_row_ray_best": "Ray (mejor plan.)",
    "integral_row_unified_model": "Modelo Unificado",
    "caption_integral": r"S\'{i}ntesis por estrategia sobre E01--E15, en las"
    r" dos configuraciones de compilaci\'{o}n.",
    "legend_integral": r"Cada celda es la \textbf{mediana} y, entre"
    r" corchetes, el rango m\'{i}nimo--m\'{a}ximo sobre los experimentos."
    r" \emph{Spd}, energ\'{i}a y VRAM son relativas al \emph{baseline}"
    r" secuencial \textbf{sin} compilar de cada experimento."
    r"\quad La mediana, y no la media geom\'{e}trica con que se resume el"
    r" \emph{speedup} agregado, porque la distribuci\'{o}n del Modelo"
    r" Unificado es fuertemente asim\'{e}trica y la geom\'{e}trica la resume"
    r" peor.\quad Ray aparece dos veces: bajo FIFO, la \'{u}nica fila"
    r" comparable a igual trabajo, y bajo el planificador m\'{a}s r\'{a}pido"
    r" de cada experimento, que poda y por lo tanto no lo es.",
}


def tt(key: str) -> str:
    """A LaTeX table string."""
    return _TABLE[key]


# ── Plot strings (matplotlib) ─────────────────────────────────────────────────

_PLOT: dict[str, str] = {
    "quality_xlabel": "Experimento",
    # Takes {sigmas}: the band width is BAND_SIGMAS, not a constant of the
    # text, and a translator has no reason to know what it is worth.
    "quality_band": "±{sigmas} sd del Baseline",
    "quality_acc_ylabel": "Δ accuracy vs. Baseline (pp)",
    "quality_loss_ylabel": "Δ pérdida vs. Baseline (%)",
    # Size / legend
    "size_small": "Modelos pequeños",
    "size_medium": "Modelos medianos",
    "size_large": "Modelos grandes",
    # Workload types, as a figure's facet title. The abbreviations the
    # tables use for the same values live in gen_tables.TYPE_NAMES: a
    # column header has three characters and a title has a line.
    "workload_ensemble": "Ensamble",
    "workload_cv": "Validación cruzada",
    "workload_hpo": "Búsqueda de hiperparámetros",
    "workload_multi_model": "Multi-modelo",
    # What the marks mean — on the figure, not only in the caption
    # Executor labels. The registry holds the English name, since it is
    # core code and core code is English; the figures of a thesis in
    # Spanish need the Spanish one, and this is where that lives.
    # Trade-off figures
    "tradeoff_xlabel": "Tiempo, relativo al Baseline",
    "tradeoff_ylabel": "Potencia media, relativa al Baseline",
    "tradeoff_iso": "energía {level}",
    "vram_law_xlabel": "Jobs del grupo (K)",
    "vram_law_ylabel": "Pico de VRAM, relativo al Baseline",
    "time_law_ylabel": "Speedup, relativo al Baseline",
    "energy_law_ylabel": "Eficiencia energética, relativa al Baseline",
    "energy_law_upper": "escala proporcional al grupo",
    "energy_law_lower": "no escala con el grupo",
    "vram_law_upper": "cada job paga su memoria entera",
    "vram_law_lower": "memoria de un solo job",
    "time_law_upper": "escala proporcional al grupo",
    "time_law_lower": "no escala con el grupo",
    "profile_time": "Tiempo, relativo al Baseline",
    "profile_vram": "Pico de VRAM, relativo al Baseline",
    "profile_ylabel": "Corridas que alcanzan el factor",
    # Shared axis
    "xlabel_experiment": "Experimento",
    # Wall-clock
    "wallclock_ylabel": "Tiempo de ejecución (s)",
    # Throughput
    "throughput_ylabel": "Rendimiento (muestras/s)",
    # Energy
    "energy_ylabel": "Energía (J)",
    # Energy efficiency
    "energy_eff_ylabel": "Eficiencia energética (muestras/J)",
    "energy_eff_rel_ylabel": "Eficiencia energética, relativa al Baseline",
    # Speedup
    "speedup_ylabel": "Speedup (vs. Baseline)",
    # The compile factor, as a ratio against how long there is to amortise
    # it. Which side of 1 means what is the caption's business.
    "compile_effect_ylabel": "Tiempo compilando / tiempo sin compilar",
    "compile_effect_xlabel": "Duración del experimento (Baseline secuencial, sin compilar)",
    "compile_effect_key": "{name}  ({breakeven} s)",
    "compile_effect_law": "ley común de amortización",
    "compile_effect_even": "compilar no cambia nada",
    # The two levels of the factor, as the key of a bar figure names them.
    "compile_off": "sin compilar",
    "compile_on": "compilando",
    # GPU utilization
    "gpu_util_ylabel": "Utilización GPU (%)",
    # VRAM
    "vram_ylabel": "VRAM pico (MB)",
    # Scatter
    "scatter_xlabel": "Utilización Media de GPU (%)",
    "scatter_ylabel": "Tiempo relativo al Baseline secuencial",
    # Energy vs VRAM
    "evram_xlabel": "Pico de VRAM, relativo al Baseline",
    "evram_ylabel": "Energía consumida, relativa al Baseline",
    "evram_baseline": "Baseline",
    # Feature-sweep plots, keyed on no sweep in particular: whoever
    # declares a ladder is drawn with these. The speedup is a template
    # because what it is measured against is the sweep's first rung, of
    # the executor that declared it, and the key it replaces spelled
    # "Baseline del Modelo Unificado" into the string.
    "sweep_throughput_ylabel": "Rendimiento (muestras/s)",
    "sweep_speedup_ylabel": "Speedup (vs. {rung} del {executor})",
    "family_heterogeneous": "Heterog\u00e9neos",
    "family_struct_homog": "Homog\u00e9neos estructurales",
    "family_pure_homog": "Homog\u00e9neos puros",
    "family_other": "Otros",
    # GPU footer label
}


def pt(key: str, default: str | None = None) -> str:
    """A matplotlib figure string.

    A missing key raises, which is what catches a figure asking for a string
    nobody wrote. ``default`` opts out for the keys that are optional.
    """
    if default is None:
        return _PLOT[key]
    return _PLOT.get(key, default)
