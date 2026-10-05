"""What a study draws from: the raw results and the card it is filtered to."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd

from gen.core.results import results


@dataclass(frozen=True)
class Context:
    groups: pd.DataFrame
    individual: pd.DataFrame
    out_dir: Path
    gpu_filter: str | None = None


def context(out_dir: Path, gpu: str) -> Context:
    raw = results()
    return Context(raw.groups, raw.individual, out_dir, gpu)
