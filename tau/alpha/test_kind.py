"""tau/alpha: открытый вид и реестр видов продукта."""

from __future__ import annotations

import json

import pytest

from hellen_alphabet.psi.contracts.alpha import Kind, KindRegistry, UnknownKindError


@pytest.mark.parametrize(
    "name",
    [
        "a",
        "summary",
        "session_created",
        "turn_user",
        "a1_b2",
        "agent.session",
        "hellen.agent.turn",
        "video.collection_item",
    ],
)
def test_valid_kind(name: str) -> None:
    kind = Kind(name)
    assert kind == name
    assert str(kind) == name
    assert json.dumps(kind) == f'"{name}"'
    assert len({kind, Kind(name)}) == 1


@pytest.mark.parametrize(
    "name",
    [
        "",
        "Session",
        "1session",
        "session-created",
        "session created",
        "session..turn",
        "session.",
        ".session",
        "сессия",
    ],
)
def test_invalid_kind(name: str) -> None:
    with pytest.raises(ValueError):
        Kind(name)


def test_registry_requires_declared_kind() -> None:
    registry = KindRegistry(["summary"])
    assert registry.known("summary")
    assert registry.require("summary") == "summary"
    with pytest.raises(UnknownKindError) as error:
        registry.require("turn_user")
    assert error.value.kind == Kind("turn_user")
    assert "turn_user" in str(error.value)


def test_registry_registration_is_idempotent() -> None:
    registry = KindRegistry()
    first = registry.register("summary")
    second = registry.register("summary")
    assert first == second
    assert registry.kinds() == (first,)
    assert len(registry.kinds()) == 1


def test_registry_rejects_invalid_kind() -> None:
    with pytest.raises(ValueError):
        KindRegistry(["Session"])


def test_registry_known_is_false_for_invalid_kind() -> None:
    registry = KindRegistry(["summary"])
    assert not registry.known("Session")
    assert not registry.known("turn_user")


def test_registries_are_isolated() -> None:
    first = KindRegistry(["summary"])
    second = KindRegistry()
    assert first.known("summary")
    assert not second.known("summary")


def test_kinds_are_sorted() -> None:
    registry = KindRegistry(["turn_user", "summary", "session_created"])
    assert registry.kinds() == (Kind("session_created"), Kind("summary"), Kind("turn_user"))
