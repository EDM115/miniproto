# chatBannedRights

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/chat-banned-rights/

## Signature

```tl
chatBannedRights#9f120418 flags:# view_messages:flags.0?true send_messages:flags.1?true send_media:flags.2?true send_stickers:flags.3?true send_gifs:flags.4?true send_games:flags.5?true send_inline:flags.6?true embed_links:flags.7?true send_polls:flags.8?true change_info:flags.10?true invite_users:flags.15?true pin_messages:flags.17?true manage_topics:flags.18?true send_photos:flags.19?true send_videos:flags.20?true send_roundvideos:flags.21?true send_audios:flags.22?true send_voices:flags.23?true send_docs:flags.24?true send_plain:flags.25?true edit_rank:flags.26?true send_reactions:flags.27?true manage_linked_peers:flags.28?true until_date:int = ChatBannedRights;
```

## Result type

`ChatBannedRights`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| view_messages | flags.0?true | flags.0 | — |  |
| send_messages | flags.1?true | flags.1 | — |  |
| send_media | flags.2?true | flags.2 | — |  |
| send_stickers | flags.3?true | flags.3 | — |  |
| send_gifs | flags.4?true | flags.4 | — |  |
| send_games | flags.5?true | flags.5 | — |  |
| send_inline | flags.6?true | flags.6 | — |  |
| embed_links | flags.7?true | flags.7 | — |  |
| send_polls | flags.8?true | flags.8 | — |  |
| change_info | flags.10?true | flags.10 | — |  |
| invite_users | flags.15?true | flags.15 | — |  |
| pin_messages | flags.17?true | flags.17 | — |  |
| manage_topics | flags.18?true | flags.18 | — |  |
| send_photos | flags.19?true | flags.19 | — |  |
| send_videos | flags.20?true | flags.20 | — |  |
| send_roundvideos | flags.21?true | flags.21 | — |  |
| send_audios | flags.22?true | flags.22 | — |  |
| send_voices | flags.23?true | flags.23 | — |  |
| send_docs | flags.24?true | flags.24 | — |  |
| send_plain | flags.25?true | flags.25 | — |  |
| edit_rank | flags.26?true | flags.26 | — |  |
| send_reactions | flags.27?true | flags.27 | — |  |
| manage_linked_peers | flags.28?true | flags.28 | — |  |
| until_date | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| view_messages | 0 | Controlled by `flags`; present when this bit is set. |
| send_messages | 1 | Controlled by `flags`; present when this bit is set. |
| send_media | 2 | Controlled by `flags`; present when this bit is set. |
| send_stickers | 3 | Controlled by `flags`; present when this bit is set. |
| send_gifs | 4 | Controlled by `flags`; present when this bit is set. |
| send_games | 5 | Controlled by `flags`; present when this bit is set. |
| send_inline | 6 | Controlled by `flags`; present when this bit is set. |
| embed_links | 7 | Controlled by `flags`; present when this bit is set. |
| send_polls | 8 | Controlled by `flags`; present when this bit is set. |
| change_info | 10 | Controlled by `flags`; present when this bit is set. |
| invite_users | 15 | Controlled by `flags`; present when this bit is set. |
| pin_messages | 17 | Controlled by `flags`; present when this bit is set. |
| manage_topics | 18 | Controlled by `flags`; present when this bit is set. |
| send_photos | 19 | Controlled by `flags`; present when this bit is set. |
| send_videos | 20 | Controlled by `flags`; present when this bit is set. |
| send_roundvideos | 21 | Controlled by `flags`; present when this bit is set. |
| send_audios | 22 | Controlled by `flags`; present when this bit is set. |
| send_voices | 23 | Controlled by `flags`; present when this bit is set. |
| send_docs | 24 | Controlled by `flags`; present when this bit is set. |
| send_plain | 25 | Controlled by `flags`; present when this bit is set. |
| edit_rank | 26 | Controlled by `flags`; present when this bit is set. |
| send_reactions | 27 | Controlled by `flags`; present when this bit is set. |
| manage_linked_peers | 28 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChatBannedRights
```

Public access: `miniproto.raw.types.ChatBannedRights`.

## Result family

[`ChatBannedRights`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-banned-rights.md)

## Relationships

- Result family: [`ChatBannedRights`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-banned-rights.md)
- Accepted by: [`channels.editBanned()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-banned.md), [`messages.editChatDefaultBannedRights()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-chat-default-banned-rights.md), [`channel`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel.md), [`channelAdminLogEventActionDefaultBannedRights`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-default-banned-rights.md), [`channelParticipantBanned`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant-banned.md), [`chat`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat.md), [`community`](https://edm115.github.io/miniproto/reference/telegram/types/base/community.md), [`updateChatDefaultBannedRights`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-chat-default-banned-rights.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
