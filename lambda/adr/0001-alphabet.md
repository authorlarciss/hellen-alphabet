# ADR-0001: Алфавит — четыре типа, адрес и два реестра

**Статус:** принято
**Дата:** 2026-12-08

## Контекст

Продуктам экосистемы нужен общий язык ссылок, и он должен быть дешевле
любого продукта. В легаси такого языка не было: `kind` в LarStore был
закрытым `StrEnum` (новый вид — релиз ядра), URI-адресации не было,
`Capability` жил в бэкенде модели, а провенанс — только у производных
фасетов и артефактов. Устав (I1–I4) требует обратного: адрес строкой,
провенанс у любого объекта, открытый вид, объявленные возможности.

Алфавит не должен тянуть за собой ни один продукт: зависимость от ядра
модели или летописи превратила бы «общий язык» в ещё одну связь.

## Решение

`hellen-alphabet` содержит только типы и две маленькие регистры. Публичная
поверхность — `hellen_alphabet/alpha/public/`, для остальных — контракт
`hellen_alphabet/psi/contracts/alpha.py`; `ALPHABET_VERSION = 1`.

1. **Адрес.** `Address` — `hellen://<authority>/<type>/<id>`, где
   `authority` — `[a-z][a-z0-9-]*`, `type` — `[a-z][a-z0-9_-]*`, `id` —
   URL-safe токен `[A-Za-z0-9._~-]+`. Разбор строгий: другая схема,
   верхний регистр, query, fragment, percent-кодирование и лишний сегмент
   отвергаются `ValueError`. Файл: `hellen_alphabet/alpha/public/address.py`.
2. **Провенанс.** `Provenance` — `actor` (`user|agent|plugin|policy`),
   `source` (непустой токен без пробелов; `hellen://`-адрес проверяется)
   и tz-aware `at`, нормализованный в UTC. Файл:
   `hellen_alphabet/alpha/public/provenance.py`.
3. **Вид.** `Kind` — открытая строка `[a-z][a-z0-9_]*`, а не enum.
   `KindRegistry` принадлежит продукту: `register` идемпотентен,
   `require` неизвестного вида даёт `UnknownKindError`, `known` для
   невалидной строки возвращает `False`. Файл:
   `hellen_alphabet/alpha/public/kind.py`.
4. **Возможность.** `Capability` — `readonly`, `editable`, `artifacts`,
   `similarity`, `sync`; объявление — `frozenset[Capability]`
   (`Capabilities`). `parse_capabilities` отвергает неизвестное значение
   и пару `readonly` + `editable`. Файл:
   `hellen_alphabet/alpha/public/capability.py`.
5. **Резолвер.** `IResolver` — `authority` плюс async `resolve(Address)`;
   `Resolver` — диспетчер `authority` → резолвер. Незарегистрированный
   authority — `UnknownAuthorityError`; чужой authority не отбирается
   молча. Файл: `hellen_alphabet/alpha/public/resolver.py`.

## Последствия

Плюсы: один синтаксис ссылок на всю экосистему; новый вид не требует
релиза алфавита; провенанс и возможности нельзя «забыть» — они в типе;
резолвер не знает продуктов, продукты не знают друг о друге.

Минусы: `Address.id` намеренно узкий — продукты обязаны использовать
URL-safe идентификаторы; `Provenance` требует `Actor`, а не произвольную
строку; `KindRegistry` и `Resolver` — состояние в экземпляре, его нужно
создавать и наполнять; на границе JSON нужна явная конвертация
(`Actor(raw)`, `Kind(raw)`, `parse_capabilities(raw)`).

## Альтернативы

- **Закрытый `StrEnum` для `Kind`** — отклонено: новый вид становился бы
  релизом ядра (ошибка LarStore).
- **Pydantic для DTO** — отклонено: алфавит не должен тянуть зависимость;
  проверки в `__post_init__` и конструкторах достаточны.
- **`Address` как обычная строка** — отклонено: каждый продукт завёл бы
  свой парсер и своё представление о каноне.
- **`Capability` как `IntFlag`** — отклонено: JSON-протоколу нужны имена,
  а не биты.
- **Резолвер в каждом продукте** — отклонено: появился бы второй язык
  ссылок (I1).

## Проверка

- `tau/alpha/test_address.py` — round-trip и отказы неканонических форм.
- `tau/alpha/test_provenance.py` — UTC, tz-aware `at`, `source`.
- `tau/alpha/test_kind.py` — открытость, реестр, изоляция реестров.
- `tau/alpha/test_capability.py` — словарь и конфликт `readonly`/`editable`.
- `tau/alpha/test_resolver.py` — диспетчеризация и отказы.
- `tau/alpha/test_contract.py` — поверхность контракта и версия алфавита.

Проверено: `hellen check .` в этом репозитории.
