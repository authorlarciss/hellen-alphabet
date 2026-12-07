# hellen-alphabet

Алфавит экосистемы Hellenic: четыре типа, без которых продукты не могут
ссылаться друг на друга. Код — `hellen_alphabet/alpha/public/`, наружу —
через `hellen_alphabet/psi/contracts/alpha.py`.

## Что здесь есть

| Имя | Смысл |
|---|---|
| `Address` | `hellen://<authority>/<type>/<id>` — единственная схема ссылок |
| `Provenance` | `actor`, `source`, tz-aware `at`: объекта без происхождения нет |
| `Kind` + `KindRegistry` | открытый вид; новый вид — регистрация, не релиз ядра |
| `Capability` | `readonly`, `editable`, `artifacts`, `similarity`, `sync` |
| `Resolver` | один диспетчер адресов: `authority` → `IResolver` |

`ALPHABET_VERSION = 1` — версия типов. Меняется только вместе с ломающим
изменением; пятый тип — повод пересобрать алфавит, а не «добавить ещё один».

## Пример

```python
from hellen_alphabet.psi.contracts.alpha import (
    Actor,
    Address,
    Capability,
    KindRegistry,
    Provenance,
    parse_capabilities,
)

address = Address.parse("hellen://ledger/session/01J2Z")
kinds = KindRegistry(["session_created", "turn_user"])
kind = kinds.require("session_created")
provenance = Provenance.now(Actor.AGENT, "runtime")
capabilities = parse_capabilities(["readonly", "artifacts"])
```

## Границы

- Алфавит не знает ни одного продукта и не делает ввода-вывода.
- Зависимостей нет: только стандартная библиотека.
- `hellen://` — единственная схема. `axis://` и `agora://` не вводятся:
  иначе каждый продукт заведёт свой язык ссылок.
- `KindRegistry` и `Resolver` — экземпляры, а не глобальное состояние:
  реестр принадлежит продукту.

## Проверка

```bash
uv sync --extra dev
make check          # или: hellen check .
```

Контракт зафиксирован тестами `tau/alpha/`; `tau/alpha/test_contract.py`
проверяет ровно ту поверхность, которую видят продукты.
