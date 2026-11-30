---
title: "forumTopic"
description: "Telegram type forumTopic returning ForumTopic."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "forumTopic"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xfcdad815"
---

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

[`ForumTopic`](/reference/telegram/types/results/forum-topic/)

## Relationships

- Result family: [`ForumTopic`](/reference/telegram/types/results/forum-topic/)
- Related constructors: [`forumTopicDeleted`](/reference/telegram/types/base/forum-topic-deleted/)
- Accepted by: [`channelAdminLogEventActionCreateTopic`](/reference/telegram/types/base/channel-admin-log-event-action-create-topic/), [`channelAdminLogEventActionDeleteTopic`](/reference/telegram/types/base/channel-admin-log-event-action-delete-topic/), [`channelAdminLogEventActionEditTopic`](/reference/telegram/types/base/channel-admin-log-event-action-edit-topic/), [`channelAdminLogEventActionPinTopic`](/reference/telegram/types/base/channel-admin-log-event-action-pin-topic/), [`messages.channelMessages`](/reference/telegram/types/messages/channel-messages/), [`messages.dialogs`](/reference/telegram/types/messages/dialogs/), [`messages.dialogsSlice`](/reference/telegram/types/messages/dialogs-slice/), [`messages.forumTopics`](/reference/telegram/types/messages/forum-topics/), [`messages.messages`](/reference/telegram/types/messages/messages/), [`messages.messagesSlice`](/reference/telegram/types/messages/messages-slice/), [`messages.peerDialogs`](/reference/telegram/types/messages/peer-dialogs/), [`updates.channelDifference`](/reference/telegram/types/updates/channel-difference/), [`updates.channelDifferenceTooLong`](/reference/telegram/types/updates/channel-difference-too-long/), [`updates.difference`](/reference/telegram/types/updates/difference/), [`updates.differenceSlice`](/reference/telegram/types/updates/difference-slice/)

[Schema sources](/reference/telegram/#provenance)
