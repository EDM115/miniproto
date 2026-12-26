# richButtonStyle

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/rich-button-style/

## Signature

```tl
richButtonStyle#03c610bd flags:# bg_primary:flags.0?true bg_danger:flags.1?true bg_success:flags.2?true link:flags.3?true = RichButtonStyle;
```

## Result type

`RichButtonStyle`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| bg_primary | flags.0?true | flags.0 | — |  |
| bg_danger | flags.1?true | flags.1 | — |  |
| bg_success | flags.2?true | flags.2 | — |  |
| link | flags.3?true | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| bg_primary | 0 | Controlled by `flags`; present when this bit is set. |
| bg_danger | 1 | Controlled by `flags`; present when this bit is set. |
| bg_success | 2 | Controlled by `flags`; present when this bit is set. |
| link | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import RichButtonStyle
```

Public access: `miniproto.raw.types.RichButtonStyle`.

## Result family

[`RichButtonStyle`](https://edm115.github.io/miniproto/reference/telegram/types/results/rich-button-style.md)

## Relationships

- Result family: [`RichButtonStyle`](https://edm115.github.io/miniproto/reference/telegram/types/results/rich-button-style.md)
- Accepted by: [`pageButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-button.md), [`textButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-button.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
