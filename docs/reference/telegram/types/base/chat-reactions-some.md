---
title: "chatReactionsSome"
description: "Telegram type chatReactionsSome returning ChatReactions."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatReactionsSome"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x661d4037"
---

## Signature

```tl
chatReactionsSome#661d4037 reactions:Vector<Reaction> = ChatReactions;
```

## Result type

`ChatReactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| reactions | Vector<Reaction> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatReactionsSome
```

Public access: `miniproto.raw.types.ChatReactionsSome`.

## Result family

[`ChatReactions`](/reference/telegram/types/results/chat-reactions/)

## Relationships

- Result family: [`ChatReactions`](/reference/telegram/types/results/chat-reactions/)
- Related constructors: [`chatReactionsAll`](/reference/telegram/types/base/chat-reactions-all/), [`chatReactionsNone`](/reference/telegram/types/base/chat-reactions-none/)
- Accepted by: [`messages.setChatAvailableReactions()`](/reference/telegram/functions/messages/set-chat-available-reactions/), [`channelAdminLogEventActionChangeAvailableReactions`](/reference/telegram/types/base/channel-admin-log-event-action-change-available-reactions/), [`channelFull`](/reference/telegram/types/base/channel-full/), [`chatFull`](/reference/telegram/types/base/chat-full/)

[Schema sources](/reference/telegram/#provenance)
