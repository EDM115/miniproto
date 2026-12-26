---
title: "inlineQueryPeerTypeChat"
description: "Telegram type inlineQueryPeerTypeChat returning InlineQueryPeerType."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inlineQueryPeerTypeChat"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xd766c50a"
---

## Signature

```tl
inlineQueryPeerTypeChat#d766c50a = InlineQueryPeerType;
```

## Result type

`InlineQueryPeerType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import InlineQueryPeerTypeChat
```

Public access: `miniproto.raw.types.InlineQueryPeerTypeChat`.

## Result family

[`InlineQueryPeerType`](/reference/telegram/types/results/inline-query-peer-type/)

## Relationships

- Result family: [`InlineQueryPeerType`](/reference/telegram/types/results/inline-query-peer-type/)
- Related constructors: [`inlineQueryPeerTypeBotPM`](/reference/telegram/types/base/inline-query-peer-type-bot-pm/), [`inlineQueryPeerTypeBroadcast`](/reference/telegram/types/base/inline-query-peer-type-broadcast/), [`inlineQueryPeerTypeMegagroup`](/reference/telegram/types/base/inline-query-peer-type-megagroup/), [`inlineQueryPeerTypePM`](/reference/telegram/types/base/inline-query-peer-type-pm/), [`inlineQueryPeerTypeSameBotPM`](/reference/telegram/types/base/inline-query-peer-type-same-bot-pm/)
- Accepted by: [`messages.savePreparedInlineMessage()`](/reference/telegram/functions/messages/save-prepared-inline-message/), [`inlineButtonTypeSwitchInline`](/reference/telegram/types/base/inline-button-type-switch-inline/), [`messages.preparedInlineMessage`](/reference/telegram/types/messages/prepared-inline-message/), [`updateBotInlineQuery`](/reference/telegram/types/base/update-bot-inline-query/)

[Schema sources](/reference/telegram/#provenance)
