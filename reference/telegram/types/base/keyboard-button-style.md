# keyboardButtonStyle

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/keyboard-button-style/

## Signature

```tl
keyboardButtonStyle#4fdd3430 flags:# bg_primary:flags.0?true bg_danger:flags.1?true bg_success:flags.2?true icon:flags.3?long = KeyboardButtonStyle;
```

## Result type

`KeyboardButtonStyle`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| bg_primary | flags.0?true | flags.0 | — |  |
| bg_danger | flags.1?true | flags.1 | — |  |
| bg_success | flags.2?true | flags.2 | — |  |
| icon | flags.3?long | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| bg_primary | 0 | Controlled by `flags`; present when this bit is set. |
| bg_danger | 1 | Controlled by `flags`; present when this bit is set. |
| bg_success | 2 | Controlled by `flags`; present when this bit is set. |
| icon | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import KeyboardButtonStyle
```

Public access: `miniproto.raw.types.KeyboardButtonStyle`.

## Result family

[`KeyboardButtonStyle`](https://edm115.github.io/miniproto/reference/telegram/types/results/keyboard-button-style.md)

## Relationships

- Result family: [`KeyboardButtonStyle`](https://edm115.github.io/miniproto/reference/telegram/types/results/keyboard-button-style.md)
- Accepted by: [`keyboardButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/keyboard-button.md), [`keyboardInlineButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/keyboard-inline-button.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
