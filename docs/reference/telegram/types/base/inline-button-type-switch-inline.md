---
title: "inlineButtonTypeSwitchInline"
description: "Telegram type inlineButtonTypeSwitchInline returning InlineButtonType."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inlineButtonTypeSwitchInline"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x93773ff5"
---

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

[`InlineButtonType`](/reference/telegram/types/results/inline-button-type/)

## Relationships

- Result family: [`InlineButtonType`](/reference/telegram/types/results/inline-button-type/)
- Related constructors: [`inlineButtonTypeBuy`](/reference/telegram/types/base/inline-button-type-buy/), [`inlineButtonTypeCallback`](/reference/telegram/types/base/inline-button-type-callback/), [`inlineButtonTypeCopy`](/reference/telegram/types/base/inline-button-type-copy/), [`inlineButtonTypeDisabled`](/reference/telegram/types/base/inline-button-type-disabled/), [`inlineButtonTypeGame`](/reference/telegram/types/base/inline-button-type-game/), [`inlineButtonTypeUrl`](/reference/telegram/types/base/inline-button-type-url/), [`inlineButtonTypeUrlAuth`](/reference/telegram/types/base/inline-button-type-url-auth/), [`inlineButtonTypeUserProfile`](/reference/telegram/types/base/inline-button-type-user-profile/), [`inlineButtonTypeWebView`](/reference/telegram/types/base/inline-button-type-web-view/), [`inputInlineButtonTypeUrlAuth`](/reference/telegram/types/base/input-inline-button-type-url-auth/), [`inputInlineButtonTypeUserProfile`](/reference/telegram/types/base/input-inline-button-type-user-profile/)
- Accepted by: [`keyboardInlineButton`](/reference/telegram/types/base/keyboard-inline-button/), [`pageButton`](/reference/telegram/types/base/page-button/), [`textButton`](/reference/telegram/types/base/text-button/)

[Schema sources](/reference/telegram/#provenance)
