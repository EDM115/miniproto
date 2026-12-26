# keyboardInlineButton

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/keyboard-inline-button/

## Signature

```tl
keyboardInlineButton#11c1a322 flags:# style:flags.10?KeyboardButtonStyle text:string type:InlineButtonType = KeyboardInlineButton;
```

## Result type

`KeyboardInlineButton`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| style | flags.10?KeyboardButtonStyle | flags.10 | — |  |
| text | string | — | — |  |
| type | InlineButtonType | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| style | 10 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import KeyboardInlineButton
```

Public access: `miniproto.raw.types.KeyboardInlineButton`.

## Result family

[`KeyboardInlineButton`](https://edm115.github.io/miniproto/reference/telegram/types/results/keyboard-inline-button.md)

## Relationships

- Result family: [`KeyboardInlineButton`](https://edm115.github.io/miniproto/reference/telegram/types/results/keyboard-inline-button.md)
- Accepted by: [`keyboardInlineButtonRow`](https://edm115.github.io/miniproto/reference/telegram/types/base/keyboard-inline-button-row.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
