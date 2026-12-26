# inputBusinessIntro

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-business-intro/

## Signature

```tl
inputBusinessIntro#09c469cd flags:# title:string description:string sticker:flags.0?InputDocument = InputBusinessIntro;
```

## Result type

`InputBusinessIntro`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| title | string | — | — |  |
| description | string | — | — |  |
| sticker | flags.0?InputDocument | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| sticker | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputBusinessIntro
```

Public access: `miniproto.raw.types.InputBusinessIntro`.

## Result family

[`InputBusinessIntro`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-business-intro.md)

## Relationships

- Result family: [`InputBusinessIntro`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-business-intro.md)
- Accepted by: [`account.updateBusinessIntro()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-business-intro.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
