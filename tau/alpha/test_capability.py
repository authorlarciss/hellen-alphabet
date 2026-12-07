"""tau/alpha: возможности объекта и их противоречия."""

from __future__ import annotations

import json

import pytest

from hellen_alphabet.psi.contracts.alpha import Capability, parse_capabilities


def test_capability_dictionary_is_fixed() -> None:
    assert {capability.value for capability in Capability} == {
        "readonly",
        "editable",
        "artifacts",
        "similarity",
        "sync",
    }


def test_parse_is_order_independent_and_deduplicates() -> None:
    capabilities = parse_capabilities(["sync", "readonly", "sync"])
    assert capabilities == frozenset({Capability.SYNC, Capability.READONLY})
    assert isinstance(capabilities, frozenset)


def test_readonly_and_editable_conflict() -> None:
    with pytest.raises(ValueError, match="взаимоисключающи"):
        parse_capabilities(["readonly", "editable"])


def test_unknown_capability_rejected() -> None:
    with pytest.raises(ValueError):
        parse_capabilities(["readonly", "teleport"])


def test_empty_declaration_is_allowed() -> None:
    assert parse_capabilities([]) == frozenset()


def test_capability_is_string_serializable() -> None:
    assert Capability.READONLY.value == "readonly"
    assert json.dumps(Capability.EDITABLE) == '"editable"'
