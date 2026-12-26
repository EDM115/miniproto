# inlineButtonTypeSwitchInline

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-switch-inline/

## Signature

```tl
inlineButtonTypeSwitchInline#93773ff5 flags:# same_peer:flags.0?true query:string peer_types:flags.1?Vector<InlineQueryPeerType> = InlineButtonType;
```

## Result type

`InlineButtonType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| same_peer | flags.0?true | flags.0 | — |  |
| query | string | — | — |  |
| peer_types | flags.1?Vector<InlineQueryPeerType> | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| same_peer | 0 | Controlled by `flags`; present when this bit is set. |
| peer_types | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InlineButtonTypeSwitchInline
```

Public access: `miniproto.raw.types.InlineButtonTypeSwitchInline`.

## Result family

[`InlineButtonType`](https://edm115.github.io/miniproto/reference/telegram/types/results/inline-button-type.md)

## Relationships

- Result family: [`InlineButtonType`](https://edm115.github.io/miniproto/reference/telegram/types/results/inline-button-type.md)
- Related constructors: [`inlineButtonTypeBuy`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-buy.md), [`inlineButtonTypeCallback`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-callback.md), [`inlineButtonTypeCopy`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-copy.md), [`inlineButtonTypeDisabled`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-disabled.md), [`inlineButtonTypeGame`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-game.md), [`inlineButtonTypeUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-url.md), [`inlineButtonTypeUrlAuth`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-url-auth.md), [`inlineButtonTypeUserProfile`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-user-profile.md), [`inlineButtonTypeWebView`](https://edm115.github.io/miniproto/reference/telegram/types/base/inline-button-type-web-view.md), [`inputInlineButtonTypeUrlAuth`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-inline-button-type-url-auth.md), [`inputInlineButtonTypeUserProfile`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-inline-button-type-user-profile.md)
- Accepted by: [`keyboardInlineButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/keyboard-inline-button.md), [`pageButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/page-button.md), [`textButton`](https://edm115.github.io/miniproto/reference/telegram/types/base/text-button.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
