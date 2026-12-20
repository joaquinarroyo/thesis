"""The thesis's campaign as a fugue plugin.

Two halves that import differently on purpose:

* :mod:`fugue_thesis.experiments` is data — E01–E17 and the ablation — with no
  import of fugue or torch, so ``gen`` reads it to draw the figures.
* :mod:`fugue_thesis.plugin` registers the experiments, the models and the
  datasets into fugue. fugue imports it through the ``fugue.plugins`` entry
  point once this package is installed with the ``fugue`` extra.

Importing this package runs neither: it is only the namespace.
"""
