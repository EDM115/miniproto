---
title: "forumTopicDeleted"
description: "Telegram type forumTopicDeleted returning ForumTopic."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "forumTopicDeleted"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x023f109b"
---

## Signature

```tl
forumTopicDeleted#023f109b id:int = ForumTopic;
```

## Result type

`ForumTopic`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import ForumTopicDeleted
```

Public access: `miniproto.raw.types.ForumTopicDeleted`.

## Result family

[`ForumTopic`](/reference/telegram/types/results/forum-topic/)

## Relationships

- Result family: [`ForumTopic`](/reference/telegram/types/results/forum-topic/)
- Related constructors: [`forumTopic`](/reference/telegram/types/base/forum-topic/)
- Accepted by: [`channelAdminLogEventActionCreateTopic`](/reference/telegram/types/base/channel-admin-log-event-action-create-topic/), [`channelAdminLogEventActionDeleteTopic`](/reference/telegram/types/base/channel-admin-log-event-action-delete-topic/), [`channelAdminLogEventActionEditTopic`](/reference/telegram/types/base/channel-admin-log-event-action-edit-topic/), [`channelAdminLogEventActionPinTopic`](/reference/telegram/types/base/channel-admin-log-event-action-pin-topic/), [`messages.channelMessages`](/reference/telegram/types/messages/channel-messages/), [`messages.dialogs`](/reference/telegram/types/messages/dialogs/), [`messages.dialogsSlice`](/reference/telegram/types/messages/dialogs-slice/), [`messages.forumTopics`](/reference/telegram/types/messages/forum-topics/), [`messages.messages`](/reference/telegram/types/messages/messages/), [`messages.messagesSlice`](/reference/telegram/types/messages/messages-slice/), [`messages.peerDialogs`](/reference/telegram/types/messages/peer-dialogs/), [`updates.channelDifference`](/reference/telegram/types/updates/channel-difference/), [`updates.channelDifferenceTooLong`](/reference/telegram/types/updates/channel-difference-too-long/), [`updates.difference`](/reference/telegram/types/updates/difference/), [`updates.differenceSlice`](/reference/telegram/types/updates/difference-slice/)

[Schema sources](/reference/telegram/#provenance)
