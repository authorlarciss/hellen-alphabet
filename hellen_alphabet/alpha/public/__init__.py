"""Публичный API модуля alpha: алфавит экосистемы Hellenic.

Четыре типа, без которых продукты не могут ссылаться друг на друга:
`Address`, `Provenance`, `Kind`, `Capability`. Плюс два маленьких реестра
(`KindRegistry`, `Resolver`) и версия алфавита. Никакого ввода-вывода и
никаких зависимостей: алфавит не знает ни одного продукта.
"""

from __future__ import annotations

from hellen_alphabet.alpha.public.address import Address as Address
from hellen_alphabet.alpha.public.capability import Capabilities as Capabilities
from hellen_alphabet.alpha.public.capability import Capability as Capability
from hellen_alphabet.alpha.public.capability import parse_capabilities as parse_capabilities
from hellen_alphabet.alpha.public.kind import Kind as Kind
from hellen_alphabet.alpha.public.kind import KindRegistry as KindRegistry
from hellen_alphabet.alpha.public.kind import UnknownKindError as UnknownKindError
from hellen_alphabet.alpha.public.provenance import Actor as Actor
from hellen_alphabet.alpha.public.provenance import Provenance as Provenance
from hellen_alphabet.alpha.public.resolver import IResolver as IResolver
from hellen_alphabet.alpha.public.resolver import Resolver as Resolver
from hellen_alphabet.alpha.public.resolver import UnknownAuthorityError as UnknownAuthorityError
from hellen_alphabet.alpha.public.version import ALPHABET_VERSION as ALPHABET_VERSION

__all__ = [
    "ALPHABET_VERSION",
    "Actor",
    "Address",
    "Capabilities",
    "Capability",
    "IResolver",
    "Kind",
    "KindRegistry",
    "Provenance",
    "Resolver",
    "UnknownAuthorityError",
    "UnknownKindError",
    "parse_capabilities",
]
