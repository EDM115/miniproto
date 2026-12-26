---
title: "chatReactionsAll"
description: "Telegram type chatReactionsAll returning ChatReactions."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatReactionsAll"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x52928bca"
---

## Signature

```tl
chatReactionsAll#52928bca flags:# allow_custom:flags.0?true = ChatReactions;
```

## Result type

`ChatReactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| allow_custom | flags.0?true | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| allow_custom | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChatReactionsAll
```

Public access: `miniproto.raw.types.ChatReactionsAll`.

## Result family

[`ChatReactions`](/reference/telegram/types/results/chat-reactions/)

## Relationships

- Result family: [`ChatReactions`](/reference/telegram/types/results/chat-reactions/)
- Related constructors: [`chatReactionsNone`](/reference/telegram/types/base/chat-reactions-none/), [`chatReactionsSome`](/reference/telegram/types/base/chat-reactions-some/)
- Accepted by: [`messages.setChatAvailableReactions()`](/reference/telegram/functions/messages/set-chat-available-reactions/), [`channelAdminLogEventActionChangeAvailableReactions`](/reference/telegram/types/base/channel-admin-log-event-action-change-available-reactions/), [`channelFull`](/reference/telegram/types/base/channel-full/), [`chatFull`](/reference/telegram/types/base/chat-full/)

[Schema sources](/reference/telegram/#provenance)
