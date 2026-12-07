"""tau/alpha: провенанс объекта — actor, source, tz-aware at."""

from __future__ import annotations

import dataclasses
from datetime import UTC, datetime, timedelta, timezone
from typing import Any, cast

import pytest

from hellen_alphabet.psi.contracts.alpha import Actor, Provenance


def test_utc_normalization() -> None:
    at = datetime(2026, 12, 8, 12, 0, tzinfo=timezone(timedelta(hours=3)))
    provenance = Provenance(actor=Actor.USER, source="ui", at=at)
    assert provenance.at == at
    assert provenance.at.utcoffset() == timedelta(0)
    assert provenance.at.hour == 9


def test_naive_datetime_rejected() -> None:
    with pytest.raises(ValueError, match="tz-aware"):
        Provenance(actor=Actor.AGENT, source="agent", at=datetime(2026, 12, 8, 12, 0))


def test_source_accepts_address() -> None:
    provenance = Provenance(
        actor=Actor.PLUGIN,
        source="hellen://ledger/session/s1",
        at=datetime(2026, 12, 8, tzinfo=UTC),
    )
    assert provenance.source.startswith("hellen://")


def test_source_accepts_external_url() -> None:
    provenance = Provenance(
        actor=Actor.POLICY,
        source="https://example.org/rule/1",
        at=datetime(2026, 12, 8, tzinfo=UTC),
    )
    assert provenance.source == "https://example.org/rule/1"


@pytest.mark.parametrize("source", ["", " ", "ui panel", " ui", "ui "])
def test_source_rejects_empty_and_spaces(source: str) -> None:
    with pytest.raises(ValueError, match="source"):
        Provenance(actor=Actor.USER, source=source, at=datetime(2026, 12, 8, tzinfo=UTC))


def test_source_rejects_broken_hellen_address() -> None:
    with pytest.raises(ValueError, match="адрес"):
        Provenance(
            actor=Actor.USER,
            source="hellen://Axis/entity/e1",
            at=datetime(2026, 12, 8, tzinfo=UTC),
        )


def test_actor_type_is_enforced_at_runtime() -> None:
    with pytest.raises(TypeError, match="Actor"):
        Provenance(
            actor=cast(Any, "user"),
            source="ui",
            at=datetime(2026, 12, 8, tzinfo=UTC),
        )


def test_now_is_utc() -> None:
    before = datetime.now(UTC)
    provenance = Provenance.now(Actor.AGENT, "runtime")
    after = datetime.now(UTC)
    assert before <= provenance.at <= after
    assert provenance.at.utcoffset() == timedelta(0)


def test_provenance_is_frozen() -> None:
    provenance = Provenance.now(Actor.USER, "ui")
    with pytest.raises(dataclasses.FrozenInstanceError):
        provenance.source = "other"  # type: ignore[misc]
