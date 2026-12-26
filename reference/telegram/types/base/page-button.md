# pageButton

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/page-button/

## Signature

```tl
pageButton#692a5488 flags:# text:RichText type:InlineButtonType style:flags.0?RichButtonStyle = PageButton;
```

## Result type

`PageButton`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| text | RichText | — | — |  |
| type | InlineButtonType | — | — |  |
| style | flags.0?RichButtonStyle | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| style | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PageButton
```

Public access: `miniproto.raw.types.PageButton`.

## Result family

[`PageButton`](https://edm115.github.io/miniproto/reference/telegram/types/results/page-button.md)

## Relationships

- Result family: [`PageButton`](https://edm115.github.io/miniproto/reference/telegram/types/results/page-button.md)
- Accepted by: [`pageBlockButtonRow`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-block-button-row.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
