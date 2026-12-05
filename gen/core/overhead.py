"""What each process holds outside PyTorch's allocator, estimated from the runs.

The steady peak these results recorded is ``max_memory_reserved`` after the
first epoch: it leaves out cuDNN's first-step search, as intended, and also
what a process holds outside the allocator -- its CUDA context, the kernels
loaded into it, the libraries' handles. That second part is paid once per
process, which is what separates a strategy with one process per job from one
with a single process for the group, so it belongs in the figure. fugue now
measures it (``TrainingManager.steady_vram_mb``); these runs predate that, so
it is estimated here.

The MLP ensembles give it cleanly. An MLP runs no convolution, so cuDNN has
nothing to search, and the device-wide peak NVML sampled minus the steady peak
is the device's idle footprint plus what the processes hold outside the
allocator. E05 and E06 train the same MLP with five and fifteen jobs, so for
each strategy the line through the two gives both: the slope is what one more
process costs, and the intercept what the device holds with none.

* Ray, one CUDA process per job: the slope is a process's own footprint.
* MPS: the slope is a client's, smaller because the server holds the shared
  context; what the intercept carries above Ray's is the server, paid once.
* The baseline and the unified model run one process, and their difference
  over Ray's intercept is that process's footprint -- the same as Ray's slope,
  which is what makes the reading hold together.

Every other experiment bounds it from below: its device peak must cover the
idle footprint and the estimated overhead, with cuDNN's search on top. The
check below asserts that, so an estimate the data contradicts fails the render
instead of reaching the text.
"""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from gen.campaign import CATALOGUE, MAIN_GPU, baseline_slug, job_count

#: Device-peak samples come every 0.5 s and in whole MiB: a bound missed by
#: less than this is sampling, not a contradiction.
TOLERANCE_MB = 15.0

#: The strategies that run one process per job, and the one under MPS.
PROCESS_PER_JOB = ("mp", "ray")
MPS = "mp"


@dataclass(frozen=True)
class Overhead:
    """MiB a process holds outside the allocator, per compile slice."""

    idle: float
    process: dict[bool, float]
    mps_client: dict[bool, float]
    mps_server: dict[bool, float]

    def per_job(self, executor: str, compiled: bool) -> float:
        """What each job's process adds: a client's under MPS."""
        if executor == MPS:
            return self.mps_client[compiled]
        return self.process[compiled]

    def shared(self, executor: str, compiled: bool) -> float:
        """What the group adds once, whatever its size: MPS's server."""
        return self.mps_server[compiled] if executor == MPS else 0.0


def _mlp_pair() -> tuple[str, str]:
    exps = sorted(
        (
            e
            for e, c in CATALOGUE.items()
            if c.get("type") == "ensemble" and c.get("model") == "mlp"
        ),
        key=lambda e: job_count(CATALOGUE[e]),
    )
    assert len(exps) == 2, f"expected one MLP ensemble pair, found {exps}"
    return exps[0], exps[1]


def _outside(groups: pd.DataFrame) -> pd.Series:
    """Device peak minus steady peak, per (exp, executor, compile), FIFO only."""
    sched = groups.get("scheduler", pd.Series("", index=groups.index))
    sched = sched.fillna("").str.lower()
    g = groups[sched.isin(["", "fifo"])]
    g = g.assign(outside=g["vram_peak_mb"] - g["vram_steady_mb"])
    return g.groupby(["exp_id", "executor", "compile"])["outside"].mean()


def estimate(groups: pd.DataFrame) -> Overhead:
    """The overhead, fitted on the MLP pair of ``groups`` (the main card's)."""
    out = _outside(groups)
    small, large = _mlp_pair()
    k1, k2 = job_count(CATALOGUE[small]), job_count(CATALOGUE[large])

    def line(executor: str, compiled: bool) -> tuple[float, float]:
        y1 = float(out[(small, executor, compiled)])
        y2 = float(out[(large, executor, compiled)])
        slope = (y2 - y1) / (k2 - k1)
        return y1 - slope * k1, slope

    idle_by: list[float] = []
    process, client, server = {}, {}, {}
    for compiled in (False, True):
        idle, per_process = line("ray", compiled)
        mps_idle, per_client = line(MPS, compiled)
        idle_by.append(idle)
        process[compiled] = per_process
        client[compiled] = per_client
        server[compiled] = mps_idle - idle
    return Overhead(sum(idle_by) / len(idle_by), process, client, server)


def check(groups: pd.DataFrame, overhead: Overhead) -> None:
    """Every cell's device peak covers the idle footprint and the overhead."""
    out = _outside(groups)
    k_of = groups.groupby("exp_id")["K"].first()
    bad = []
    for (exp, executor, compiled), outside in out.items():
        n = int(k_of[exp]) if executor in PROCESS_PER_JOB else 1
        need = (
            overhead.idle
            + n * overhead.per_job(executor, bool(compiled))
            + overhead.shared(executor, bool(compiled))
        )
        if outside < need - TOLERANCE_MB:
            bad.append(
                f"{exp} {executor} compiled={compiled}: {outside:.0f} < {need:.0f}"
            )
    assert not bad, "process overhead contradicted by the device peak:\n" + "\n".join(
        bad
    )


def apply(
    groups: pd.DataFrame, individual: pd.DataFrame
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Add the overhead to the main card's steady peaks, jobs and groups.

    A job's row gains its process's footprint. A group's figure is rebuilt
    from its jobs as fugue does: the sum over the jobs for one process per
    job, plus MPS's server once; the largest for one process. A trial a
    pruning scheduler stopped at its first epoch has no steady peak and no
    longer holds memory, so the group sums the trials that went on.
    """
    main = groups["gpu_name"].astype(str).str.contains(MAIN_GPU, case=False)
    overhead = estimate(groups[main])
    check(groups[main], overhead)

    executor_of = groups.set_index("group_id")["executor"]
    compiled_of = groups.set_index("group_id")["compile"].astype(bool)
    on_main = individual["group_id"].isin(groups.loc[main, "group_id"])
    individual = individual.copy()
    rows = on_main & individual["vram_steady_mb"].notna()
    individual.loc[rows, "vram_steady_mb"] = [
        v + overhead.per_job(executor_of[g], compiled_of[g])
        for v, g in zip(
            individual.loc[rows, "vram_steady_mb"], individual.loc[rows, "group_id"]
        )
    ]

    per_group = individual[on_main].groupby("group_id")["vram_steady_mb"]
    total, largest = per_group.sum(min_count=1), per_group.max()
    groups = groups.copy()
    for idx in groups.index[main]:
        gid = groups.at[idx, "group_id"]
        executor, compiled = groups.at[idx, "executor"], bool(groups.at[idx, "compile"])
        own = total.get(gid) if executor in PROCESS_PER_JOB else largest.get(gid)
        if own is None or pd.isna(own):
            continue
        groups.at[idx, "vram_steady_mb"] = own + overhead.shared(executor, compiled)
    assert baseline_slug() not in PROCESS_PER_JOB
    return groups, individual
