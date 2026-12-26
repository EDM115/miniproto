# keyboardButton

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/keyboard-button/

## Signature

```tl
keyboardButton#2f67a72f flags:# style:flags.10?KeyboardButtonStyle text:string type:ButtonType = KeyboardButton;
```

## Result type

`KeyboardButton`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| style | flags.10?KeyboardButtonStyle | flags.10 | — |  |
| text | string | — | — |  |
| type | ButtonType | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| style | 10 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import KeyboardButton
```

Public access: `miniproto.raw.types.KeyboardButton`.

## Result family

[`KeyboardButton`](https://edm115.github.io/miniproto/reference/telegram/types/results/keyboard-button.md)

## Relationships

- Result family: [`KeyboardButton`](https://edm115.github.io/miniproto/reference/telegram/types/results/keyboard-button.md)
- Accepted by: [`bots.requestWebViewButton()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/request-web-view-button.md), [`keyboardButtonRow`](https://edm115.github.io/miniproto/reference/telegram/types/base/keyboard-button-row.md)
- Returned by: [`bots.getRequestedWebViewButton()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-requested-web-view-button.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
