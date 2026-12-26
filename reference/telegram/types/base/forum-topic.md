# forumTopic

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/forum-topic/

## Signature

```tl
forumTopic#fcdad815 flags:# my:flags.1?true closed:flags.2?true pinned:flags.3?true short:flags.5?true hidden:flags.6?true title_missing:flags.7?true id:int date:int peer:Peer title:string icon_color:int icon_emoji_id:flags.0?long top_message:int read_inbox_max_id:int read_outbox_max_id:int unread_count:int unread_mentions_count:int unread_reactions_count:int unread_poll_votes_count:int from_id:Peer notify_settings:PeerNotifySettings draft:flags.4?DraftMessage = ForumTopic;
```

## Result type

`ForumTopic`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| my | flags.1?true | flags.1 | — |  |
| closed | flags.2?true | flags.2 | — |  |
| pinned | flags.3?true | flags.3 | — |  |
| short | flags.5?true | flags.5 | — |  |
| hidden | flags.6?true | flags.6 | — |  |
| title_missing | flags.7?true | flags.7 | — |  |
| id | int | — | — |  |
| date | int | — | — |  |
| peer | Peer | — | — |  |
| title | string | — | — |  |
| icon_color | int | — | — |  |
| icon_emoji_id | flags.0?long | flags.0 | — |  |
| top_message | int | — | — |  |
| read_inbox_max_id | int | — | — |  |
| read_outbox_max_id | int | — | — |  |
| unread_count | int | — | — |  |
| unread_mentions_count | int | — | — |  |
| unread_reactions_count | int | — | — |  |
| unread_poll_votes_count | int | — | — |  |
| from_id | Peer | — | — |  |
| notify_settings | PeerNotifySettings | — | — |  |
| draft | flags.4?DraftMessage | flags.4 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| my | 1 | Controlled by `flags`; present when this bit is set. |
| closed | 2 | Controlled by `flags`; present when this bit is set. |
| pinned | 3 | Controlled by `flags`; present when this bit is set. |
| short | 5 | Controlled by `flags`; present when this bit is set. |
| hidden | 6 | Controlled by `flags`; present when this bit is set. |
| title_missing | 7 | Controlled by `flags`; present when this bit is set. |
| icon_emoji_id | 0 | Controlled by `flags`; present when this bit is set. |
| draft | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ForumTopic
```

Public access: `miniproto.raw.types.ForumTopic`.

## Result family

[`ForumTopic`](https://edm115.github.io/miniproto/reference/telegram/types/results/forum-topic.md)

## Relationships

- Result family: [`ForumTopic`](https://edm115.github.io/miniproto/reference/telegram/types/results/forum-topic.md)
- Related constructors: [`forumTopicDeleted`](https://edm115.github.io/miniproto/reference/telegram/types/base/forum-topic-deleted.md)
- Accepted by: [`channelAdminLogEventActionCreateTopic`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-create-topic.md), [`channelAdminLogEventActionDeleteTopic`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-delete-topic.md), [`channelAdminLogEventActionEditTopic`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-edit-topic.md), [`channelAdminLogEventActionPinTopic`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-pin-topic.md), [`messages.channelMessages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/channel-messages.md), [`messages.dialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs.md), [`messages.dialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs-slice.md), [`messages.forumTopics`](https://edm115.github.io/miniproto/reference/telegram/types/messages/forum-topics.md), [`messages.messages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages.md), [`messages.messagesSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages-slice.md), [`messages.peerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/peer-dialogs.md), [`updates.channelDifference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference.md), [`updates.channelDifferenceTooLong`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference-too-long.md), [`updates.difference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference.md), [`updates.differenceSlice`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-slice.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
