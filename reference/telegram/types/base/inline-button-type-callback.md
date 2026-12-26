# inlineButtonTypeCallback

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-callback/

## Signature

```tl
inlineButtonTypeCallback#2955bc38 flags:# requires_password:flags.0?true data:bytes = InlineButtonType;
```

## Result type

`InlineButtonType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| requires_password | flags.0?true | flags.0 | — |  |
| data | bytes | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| requires_password | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InlineButtonTypeCallback
```

Public access: `miniproto.raw.types.InlineButtonTypeCallback`.

## Result family

[`InlineButtonType`](https://edm115.github.io/miniproto/reference/telegram/types/results/inline-button-type.md)

## Relationships

- Result family: [`InlineButtonType`](https://edm115.github.io/miniproto/reference/telegram/types/results/inline-button-type.md)
- Related constructors: [`inlineButtonTypeBuy`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-buy.md), [`inlineButtonTypeCopy`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-copy.md), [`inlineButtonTypeDisabled`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-disabled.md), [`inlineButtonTypeGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-game.md), [`inlineButtonTypeSwitchInline`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-switch-inline.md), [`inlineButtonTypeUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-url.md), [`inlineButtonTypeUrlAuth`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-url-auth.md), [`inlineButtonTypeUserProfile`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-user-profile.md), [`inlineButtonTypeWebView`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-web-view.md), [`inputInlineButtonTypeUrlAuth`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-inline-button-type-url-auth.md), [`inputInlineButtonTypeUserProfile`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-inline-button-type-user-profile.md)
- Accepted by: [`keyboardInlineButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/keyboard-inline-button.md), [`pageButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-button.md), [`textButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-button.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
