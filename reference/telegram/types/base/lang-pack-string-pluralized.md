# langPackStringPluralized

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/lang-pack-string-pluralized/

## Signature

```tl
langPackStringPluralized#6c47ac9f flags:# key:string zero_value:flags.0?string one_value:flags.1?string two_value:flags.2?string few_value:flags.3?string many_value:flags.4?string other_value:string = LangPackString;
```

## Result type

`LangPackString`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| key | string | — | — |  |
| zero_value | flags.0?string | flags.0 | — |  |
| one_value | flags.1?string | flags.1 | — |  |
| two_value | flags.2?string | flags.2 | — |  |
| few_value | flags.3?string | flags.3 | — |  |
| many_value | flags.4?string | flags.4 | — |  |
| other_value | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| zero_value | 0 | Controlled by `flags`; present when this bit is set. |
| one_value | 1 | Controlled by `flags`; present when this bit is set. |
| two_value | 2 | Controlled by `flags`; present when this bit is set. |
| few_value | 3 | Controlled by `flags`; present when this bit is set. |
| many_value | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import LangPackStringPluralized
```

Public access: `miniproto.raw.types.LangPackStringPluralized`.

## Result family

[`LangPackString`](https://edm115.github.io/miniproto/reference/telegram/types/results/lang-pack-string.md)

## Relationships

- Result family: [`LangPackString`](https://edm115.github.io/miniproto/reference/telegram/types/results/lang-pack-string.md)
- Related constructors: [`langPackString`](https://edm115.github.io/miniproto/reference/telegram/types/base/lang-pack-string.md), [`langPackStringDeleted`](https://edm115.github.io/miniproto/reference/telegram/types/base/lang-pack-string-deleted.md)
- Accepted by: [`langPackDifference`](https://edm115.github.io/miniproto/reference/telegram/types/base/lang-pack-difference.md)
- Returned by: [`langpack.getStrings()`](https://edm115.github.io/miniproto/reference/telegram/functions/langpack/get-strings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
