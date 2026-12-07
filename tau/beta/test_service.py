"""tau/beta: логика модуля."""

from __future__ import annotations

from hellen_alphabet.beta.public.service import describe
from hellen_alphabet.psi.contracts.alpha import Address


def test_describe() -> None:
    assert describe(Address.parse("hellen://axis/entity/e1")) == "axis:entity"
