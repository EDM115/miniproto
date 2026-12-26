# businessIntro

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/business-intro/

## Signature

```tl
businessIntro#5a0a066d flags:# title:string description:string sticker:flags.0?Document = BusinessIntro;
```

## Result type

`BusinessIntro`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| title | string | — | — |  |
| description | string | — | — |  |
| sticker | flags.0?Document | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| sticker | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BusinessIntro
```

Public access: `miniproto.raw.types.BusinessIntro`.

## Result family

[`BusinessIntro`](https://edm115.github.io/miniproto/reference/telegram/types/results/business-intro.md)

## Relationships

- Result family: [`BusinessIntro`](https://edm115.github.io/miniproto/reference/telegram/types/results/business-intro.md)
- Accepted by: [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
