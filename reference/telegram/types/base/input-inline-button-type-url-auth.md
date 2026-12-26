# inputInlineButtonTypeUrlAuth

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-inline-button-type-url-auth/

## Signature

```tl
inputInlineButtonTypeUrlAuth#9961bcb4 flags:# request_write_access:flags.0?true fwd_text:flags.1?string url:string bot:flags.2?InputUser = InlineButtonType;
```

## Result type

`InlineButtonType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| request_write_access | flags.0?true | flags.0 | — |  |
| fwd_text | flags.1?string | flags.1 | — |  |
| url | string | — | — |  |
| bot | flags.2?InputUser | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| request_write_access | 0 | Controlled by `flags`; present when this bit is set. |
| fwd_text | 1 | Controlled by `flags`; present when this bit is set. |
| bot | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputInlineButtonTypeUrlAuth
```

Public access: `miniproto.raw.types.InputInlineButtonTypeUrlAuth`.

## Result family

[`InlineButtonType`](https://edm115.github.io/miniproto/reference/telegram/types/results/inline-button-type.md)

## Relationships

- Result family: [`InlineButtonType`](https://edm115.github.io/miniproto/reference/telegram/types/results/inline-button-type.md)
- Related constructors: [`inlineButtonTypeBuy`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-buy.md), [`inlineButtonTypeCallback`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-callback.md), [`inlineButtonTypeCopy`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-copy.md), [`inlineButtonTypeDisabled`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-disabled.md), [`inlineButtonTypeGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-game.md), [`inlineButtonTypeSwitchInline`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-switch-inline.md), [`inlineButtonTypeUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-url.md), [`inlineButtonTypeUrlAuth`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-url-auth.md), [`inlineButtonTypeUserProfile`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-user-profile.md), [`inlineButtonTypeWebView`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-web-view.md), [`inputInlineButtonTypeUserProfile`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-inline-button-type-user-profile.md)
- Accepted by: [`keyboardInlineButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/keyboard-inline-button.md), [`pageButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-button.md), [`textButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-button.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
