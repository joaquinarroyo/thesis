"""Tests for fugue_thesis.gen.core.strings, the one place the figures' words live."""

from __future__ import annotations

import pytest

from fugue_thesis.gen.core import strings


def test_plot_strings_are_in_the_document_s_language() -> None:
    assert "Utilización" in strings.pt("gpu_util_ylabel")
    assert "Speedup" in strings.pt("speedup_ylabel")


def test_table_strings_are_in_the_document_s_language() -> None:
    assert strings.tt("col_model") == "Modelo"


def test_unknown_key_raises_keyerror() -> None:
    """A figure asking for a string nobody wrote must fail, not print a key."""
    with pytest.raises(KeyError):
        strings.pt("nonexistent_key")
    with pytest.raises(KeyError):
        strings.tt("nonexistent_key")


def test_a_default_opts_out_of_the_keyerror() -> None:
    assert strings.pt("nonexistent_key", default="fallback") == "fallback"


def test_a_default_does_not_override_a_written_string() -> None:
    assert strings.pt("speedup_ylabel", default="x") == strings.pt("speedup_ylabel")
