# forumTopicDeleted

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/forum-topic-deleted/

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

[`ForumTopic`](https://edm115.github.io/miniproto/reference/telegram/types/results/forum-topic.md)

## Relationships

- Result family: [`ForumTopic`](https://edm115.github.io/miniproto/reference/telegram/types/results/forum-topic.md)
- Related constructors: [`forumTopic`](https://edm115.github.io/miniproto/reference/telegram/types/base/forum-topic.md)
- Accepted by: [`channelAdminLogEventActionCreateTopic`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-create-topic.md), [`channelAdminLogEventActionDeleteTopic`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-delete-topic.md), [`channelAdminLogEventActionEditTopic`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-edit-topic.md), [`channelAdminLogEventActionPinTopic`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-pin-topic.md), [`messages.channelMessages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/channel-messages.md), [`messages.dialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs.md), [`messages.dialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs-slice.md), [`messages.forumTopics`](https://edm115.github.io/miniproto/reference/telegram/types/messages/forum-topics.md), [`messages.messages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages.md), [`messages.messagesSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages-slice.md), [`messages.peerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/peer-dialogs.md), [`updates.channelDifference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference.md), [`updates.channelDifferenceTooLong`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference-too-long.md), [`updates.difference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference.md), [`updates.differenceSlice`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-slice.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
