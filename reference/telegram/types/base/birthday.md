# birthday

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/birthday/

## Signature

```tl
birthday#6c8e1e06 flags:# day:int month:int year:flags.0?int = Birthday;
```

## Result type

`Birthday`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| day | int | — | — |  |
| month | int | — | — |  |
| year | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| year | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Birthday
```

Public access: `miniproto.raw.types.Birthday`.

## Result family

[`Birthday`](https://edm115.github.io/miniproto/reference/telegram/types/results/birthday.md)

## Relationships

- Result family: [`Birthday`](https://edm115.github.io/miniproto/reference/telegram/types/results/birthday.md)
- Accepted by: [`account.updateBirthday()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-birthday.md), [`users.suggestBirthday()`](https://edm115.github.io/miniproto/reference/telegram/functions/users/suggest-birthday.md), [`contactBirthday`](https://edm115.github.io/miniproto/reference/telegram/types/base/contact-birthday.md), [`messageActionSuggestBirthday`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-suggest-birthday.md), [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
