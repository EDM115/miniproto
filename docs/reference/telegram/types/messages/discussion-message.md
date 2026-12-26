---
title: "messages.discussionMessage"
description: "Telegram type messages.discussionMessage returning messages.DiscussionMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.discussionMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa6341782"
---

## Signature

```tl
messages.discussionMessage#a6341782 flags:# messages:Vector<Message> max_id:flags.0?int read_inbox_max_id:flags.1?int read_outbox_max_id:flags.2?int unread_count:int chats:Vector<Chat> users:Vector<User> = messages.DiscussionMessage;
```

## Result type

`messages.DiscussionMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| messages | Vector<Message> | — | — |  |
| max_id | flags.0?int | flags.0 | — |  |
| read_inbox_max_id | flags.1?int | flags.1 | — |  |
| read_outbox_max_id | flags.2?int | flags.2 | — |  |
| unread_count | int | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| max_id | 0 | Controlled by `flags`; present when this bit is set. |
| read_inbox_max_id | 1 | Controlled by `flags`; present when this bit is set. |
| read_outbox_max_id | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesDiscussionMessage
```

Public access: `miniproto.raw.types.MessagesDiscussionMessage`.

## Result family

[`messages.DiscussionMessage`](/reference/telegram/types/results/messages-discussion-message/)

## Relationships

- Result family: [`messages.DiscussionMessage`](/reference/telegram/types/results/messages-discussion-message/)
- Returned by: [`messages.getDiscussionMessage()`](/reference/telegram/functions/messages/get-discussion-message/)

[Schema sources](/reference/telegram/#provenance)
