"""The plugin half of fugue_thesis, against the fugue that ``[fugue]`` pins.

``test_fugue_thesis.py`` covers the catalogue as data. What it cannot cover is
whether fugue accepts that data: that loading the plugin registers the campaign,
that the thesis models build, that the datasets say where their files come from,
and that E01-E17 still pass the check ``fugue validate`` runs. Each needs fugue
and torch, so the whole module is skipped where they are not installed — the
``gen`` job — and runs in CI's ``plugin`` job, which installs them on CPU.

Nothing here downloads. ``$FUGUE_OFFLINE`` and the HuggingFace offline flags are
set for the whole module, datasets are only asked for their declarations or
loaded with downloads off, and the one model whose weights only come from the
network (XLM-RoBERTa) is built from the local cache or not at all.

fugue is reached through ``pytest.importorskip`` rather than an import
statement: ``test_no_fugue_import`` rejects any source file under ``tests/``
that imports it, and that guard is about ``gen``, not about this file.
"""

from __future__ import annotations

import re
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest

from fugue_thesis.catalogue import EXPERIMENTS

pytest.importorskip("fugue")
torch = pytest.importorskip("torch")
registries = pytest.importorskip("fugue.helpers.registries")
experiments = pytest.importorskip("fugue.helpers.experiments")
fugue_cli = pytest.importorskip("fugue.core.cli")

Registries = registries.Registries

THESIS_MODELS = (
    "lenet",
    "mobilenet_v3_small",
    "transformer",
    "xlm_roberta",
    "vgg16_cbam",
)
THESIS_DATASETS = ("cal_housing", "wikitext", "sst2", "imagenette", "flowers102")

#: The ``config_id`` fugue records with every group of E01-E17, computed with
#: the fugue that ``[fugue]`` pins.
#:
#: ``fugue run --resume`` skips a cell only if a recorded group carries the
#: experiment's current ``config_id``. A change here means the campaign's
#: recorded cells in ``fugue_thesis/data/`` no longer count as done: a resume would train
#: them again. So a failure is not fixed by updating the table, unless the
#: change to the definition (or to how fugue hashes it) is deliberate and its
#: cost to the recorded results is accepted.
EXPECTED_CONFIG_IDS = {
    "E01": "371f7d0197",
    "E02": "85b6c9189a",
    "E03": "1299db0548",
    "E04": "b3234db4e7",
    "E05": "047e474ac5",
    "E06": "7e8e244eaa",
    "E07": "f7df1afd6b",
    "E08": "0c68575a97",
    "E09": "3e7e37a469",
    "E10": "933a72e4ec",
    "E11": "32bcea5390",
    "E12": "c7f464c9c7",
    "E13": "68ea337376",
    "E14": "f7538615f6",
    "E15": "ecbf8bc0cc",
    "E16": "6f34b3af59",
    "E17": "b69fb25fc6",
}

#: (n_classes, in_shape) each model gets from the dataset it trains on in the
#: campaign: MNIST, CIFAR, WikiText (vocabulary, sequence), SST-2 (ids + mask,
#: sequence) and Imagenette.
MODEL_INPUTS: dict[str, tuple[int, tuple[int, ...]]] = {
    "lenet": (10, (1, 28, 28)),
    "mobilenet_v3_small": (10, (3, 32, 32)),
    "transformer": (6500, (128,)),
    "xlm_roberta": (2, (2, 128)),
    "vgg16_cbam": (10, (3, 224, 224)),
}


@pytest.fixture(scope="module", autouse=True)
def _isolated_offline_fugue(tmp_path_factory: pytest.TempPathFactory) -> Iterator[None]:
    """An empty registry directory, and no network, for every test here.

    Without the first, the experiments and profiles of whoever runs the tests
    would be merged into what is checked; without the second, a model or a
    dataset could quietly reach the network.
    """
    with pytest.MonkeyPatch.context() as mp:
        mp.setenv("FUGUE_REGISTRY_DIR", str(tmp_path_factory.mktemp("registry")))
        mp.setenv("FUGUE_OFFLINE", "1")
        for key in ("HF_HUB_OFFLINE", "HF_DATASETS_OFFLINE", "TRANSFORMERS_OFFLINE"):
            mp.setenv(key, "1")
        # Read once, here: fugue resolves the catalogue on first access and
        # loads the plugins (this package's entry point among them) as it does.
        Registries.RUNS  # noqa: B018
        yield


def test_loading_the_plugin_registers_the_whole_campaign() -> None:
    runs = Registries.RUNS
    assert set(EXPERIMENTS) <= set(runs)
    assert len([e for e in runs if re.fullmatch(r"E\d\d", e)]) == 17
    for exp_id, config in EXPERIMENTS.items():
        assert runs[exp_id] == config
    assert set(THESIS_MODELS) <= set(Registries.available_models())
    assert set(THESIS_DATASETS) <= set(Registries.available_datasets())


@pytest.mark.parametrize("name", [m for m in THESIS_MODELS if m != "xlm_roberta"])
def test_model_builds_and_runs_a_forward_pass(name: str) -> None:
    n_classes, in_shape = MODEL_INPUTS[name]
    model = Registries.build_module(name, n_classes, in_shape).eval()
    if name == "transformer":
        x = torch.randint(0, n_classes, (1, *in_shape))
        expected = (1, *in_shape, n_classes)
    else:
        x = torch.randn(1, *in_shape)
        expected = (1, n_classes)
    with torch.no_grad():
        out = model(x)
    assert tuple(out.shape) == expected


def _sst2_batch(seq_len: int) -> Any:
    """A (1, 2, S) batch in SST2Dataset's layout: token ids over a full mask."""
    ids = torch.randint(5, 100, (1, seq_len))
    return torch.stack([ids, torch.ones_like(ids)], dim=1)


def test_xlm_roberta_builds_from_the_local_cache() -> None:
    """The real checkpoint, only if it is already on disk.

    xlm-roberta-base only comes from the HuggingFace Hub, and tests do not
    download: where the cache lacks it (CI always) the forward is skipped and
    only the registration is checked. The wrapper's own logic is covered with a
    tiny random model by the next test.
    """
    assert callable(registries.MODELS.get("xlm_roberta"))
    n_classes, in_shape = MODEL_INPUTS["xlm_roberta"]
    try:
        model = Registries.build_module("xlm_roberta", n_classes, in_shape).eval()
    except OSError as exc:
        reason = str(exc).splitlines()[0]
        pytest.skip(f"xlm-roberta-base is not in the local HF cache: {reason}")
    with torch.no_grad():
        out = model(_sst2_batch(in_shape[1]))
    assert tuple(out.shape) == (1, n_classes)


def test_xlm_roberta_wrapper_unpacks_the_sst2_layout(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The wrapper around a two-layer random XLM-R: no checkpoint needed."""
    transformers = pytest.importorskip("transformers")
    cls = transformers.XLMRobertaForSequenceClassification

    def tiny(_name: str, num_labels: int) -> Any:
        config = transformers.XLMRobertaConfig(
            vocab_size=128,
            hidden_size=32,
            num_hidden_layers=2,
            num_attention_heads=2,
            intermediate_size=64,
            max_position_embeddings=160,
            num_labels=num_labels,
        )
        return cls(config)

    monkeypatch.setattr(cls, "from_pretrained", tiny)
    n_classes, in_shape = MODEL_INPUTS["xlm_roberta"]
    model = Registries.build_module("xlm_roberta", n_classes, in_shape).eval()
    with torch.no_grad():
        out = model(_sst2_batch(in_shape[1]))
    assert tuple(out.shape) == (1, n_classes)


def test_datasets_declare_their_downloads_where_prefetch_reads_them() -> None:
    """``fugue prefetch`` fetches what ``DOWNLOADS`` lists, MD5-checked.

    Only Imagenette declares a file: the others download through their own
    libraries (torchvision, HuggingFace, scikit-learn), which check what they
    fetch. The set is pinned so that declaring or dropping one is deliberate.
    """
    declared = {
        name: registries.DOWNLOADS[registries.DATASETS.key(name)]
        for name in THESIS_DATASETS
        if registries.DATASETS.key(name) in registries.DOWNLOADS
    }
    assert set(declared) == {"imagenette"}
    for files in declared.values():
        assert files
        for file in files:
            assert re.fullmatch(r"[0-9a-f]{32}", file.md5)
            assert file.urls
            assert all(url.startswith("https://") for url in file.urls)
            assert not Path(file.filename).is_absolute()


@pytest.mark.parametrize("name", THESIS_DATASETS)
def test_dataset_loader_refuses_to_download_when_told_not_to(
    name: str, tmp_path: Path
) -> None:
    """With downloads off and nothing on disk, a loader says so and fetches nothing."""
    loader = registries.DATASETS.get(name)
    with pytest.raises(FileNotFoundError, match=name):
        loader(tmp_path, False)


def test_the_campaign_passes_fugue_validate(capsys: pytest.CaptureFixture[str]) -> None:
    """The same check as ``fugue validate``, over the catalogue with the plugin.

    It warns about every pair without a RAM/VRAM profile, which is every pair
    here (an empty registry directory, no GPU); warnings do not fail it.
    """
    status = fugue_cli.ExperimentRunner.validate_experiments()
    out = capsys.readouterr().out
    errors = [line for line in out.splitlines() if "❌" in line]
    assert errors == []
    assert status == 0


def test_config_ids_are_the_recorded_ones() -> None:
    """See :data:`EXPECTED_CONFIG_IDS` for why these must not drift."""
    got = {
        exp_id: experiments.config_id(Registries.RUNS[exp_id]) for exp_id in EXPERIMENTS
    }
    assert got == EXPECTED_CONFIG_IDS
