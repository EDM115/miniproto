---
title: "chatReactionsNone"
description: "Telegram type chatReactionsNone returning ChatReactions."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatReactionsNone"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xeafc32bc"
---

## Signature

```tl
chatReactionsNone#eafc32bc = ChatReactions;
```

## Result type

`ChatReactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import ChatReactionsNone
```

Public access: `miniproto.raw.types.ChatReactionsNone`.

## Result family

[`ChatReactions`](/reference/telegram/types/results/chat-reactions/)

## Relationships

- Result family: [`ChatReactions`](/reference/telegram/types/results/chat-reactions/)
- Related constructors: [`chatReactionsAll`](/reference/telegram/types/base/chat-reactions-all/), [`chatReactionsSome`](/reference/telegram/types/base/chat-reactions-some/)
- Accepted by: [`messages.setChatAvailableReactions()`](/reference/telegram/functions/messages/set-chat-available-reactions/), [`channelAdminLogEventActionChangeAvailableReactions`](/reference/telegram/types/base/channel-admin-log-event-action-change-available-reactions/), [`channelFull`](/reference/telegram/types/base/channel-full/), [`chatFull`](/reference/telegram/types/base/chat-full/)

[Schema sources](/reference/telegram/#provenance)
