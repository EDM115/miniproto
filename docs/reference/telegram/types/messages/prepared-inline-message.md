---
title: "messages.preparedInlineMessage"
description: "Telegram type messages.preparedInlineMessage returning messages.PreparedInlineMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.preparedInlineMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xff57708d"
---

## Signature

```tl
messages.preparedInlineMessage#ff57708d query_id:long result:BotInlineResult peer_types:Vector<InlineQueryPeerType> cache_time:int users:Vector<User> = messages.PreparedInlineMessage;
```

## Result type

`messages.PreparedInlineMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| query_id | long | — | — |  |
| result | BotInlineResult | — | — |  |
| peer_types | Vector<InlineQueryPeerType> | — | — |  |
| cache_time | int | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesPreparedInlineMessage
```

Public access: `miniproto.raw.types.MessagesPreparedInlineMessage`.

## Result family

[`messages.PreparedInlineMessage`](/reference/telegram/types/results/messages-prepared-inline-message/)

## Relationships

- Result family: [`messages.PreparedInlineMessage`](/reference/telegram/types/results/messages-prepared-inline-message/)
- Returned by: [`messages.getPreparedInlineMessage()`](/reference/telegram/functions/messages/get-prepared-inline-message/)

[Schema sources](/reference/telegram/#provenance)
