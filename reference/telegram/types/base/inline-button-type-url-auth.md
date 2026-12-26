# inlineButtonTypeUrlAuth

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-url-auth/

## Signature

```tl
inlineButtonTypeUrlAuth#bfd02da2 flags:# fwd_text:flags.0?string url:string button_id:int = InlineButtonType;
```

## Result type

`InlineButtonType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| fwd_text | flags.0?string | flags.0 | — |  |
| url | string | — | — |  |
| button_id | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| fwd_text | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InlineButtonTypeUrlAuth
```

Public access: `miniproto.raw.types.InlineButtonTypeUrlAuth`.

## Result family

[`InlineButtonType`](https://edm115.github.io/miniproto/reference/telegram/types/results/inline-button-type.md)

## Relationships

- Result family: [`InlineButtonType`](https://edm115.github.io/miniproto/reference/telegram/types/results/inline-button-type.md)
- Related constructors: [`inlineButtonTypeBuy`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-buy.md), [`inlineButtonTypeCallback`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-callback.md), [`inlineButtonTypeCopy`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-copy.md), [`inlineButtonTypeDisabled`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-disabled.md), [`inlineButtonTypeGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-game.md), [`inlineButtonTypeSwitchInline`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-switch-inline.md), [`inlineButtonTypeUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-url.md), [`inlineButtonTypeUserProfile`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-user-profile.md), [`inlineButtonTypeWebView`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-web-view.md), [`inputInlineButtonTypeUrlAuth`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-inline-button-type-url-auth.md), [`inputInlineButtonTypeUserProfile`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-inline-button-type-user-profile.md)
- Accepted by: [`keyboardInlineButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/keyboard-inline-button.md), [`pageButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-button.md), [`textButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-button.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
