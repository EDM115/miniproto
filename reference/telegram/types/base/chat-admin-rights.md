# chatAdminRights

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/chat-admin-rights/

## Signature

```tl
chatAdminRights#5fb224d5 flags:# change_info:flags.0?true post_messages:flags.1?true edit_messages:flags.2?true delete_messages:flags.3?true ban_users:flags.4?true invite_users:flags.5?true pin_messages:flags.7?true add_admins:flags.9?true anonymous:flags.10?true manage_call:flags.11?true other:flags.12?true manage_topics:flags.13?true post_stories:flags.14?true edit_stories:flags.15?true delete_stories:flags.16?true manage_direct_messages:flags.17?true manage_ranks:flags.18?true manage_linked_peers:flags.19?true manage_welcome_messages:flags.20?true = ChatAdminRights;
```

## Result type

`ChatAdminRights`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| change_info | flags.0?true | flags.0 | — |  |
| post_messages | flags.1?true | flags.1 | — |  |
| edit_messages | flags.2?true | flags.2 | — |  |
| delete_messages | flags.3?true | flags.3 | — |  |
| ban_users | flags.4?true | flags.4 | — |  |
| invite_users | flags.5?true | flags.5 | — |  |
| pin_messages | flags.7?true | flags.7 | — |  |
| add_admins | flags.9?true | flags.9 | — |  |
| anonymous | flags.10?true | flags.10 | — |  |
| manage_call | flags.11?true | flags.11 | — |  |
| other | flags.12?true | flags.12 | — |  |
| manage_topics | flags.13?true | flags.13 | — |  |
| post_stories | flags.14?true | flags.14 | — |  |
| edit_stories | flags.15?true | flags.15 | — |  |
| delete_stories | flags.16?true | flags.16 | — |  |
| manage_direct_messages | flags.17?true | flags.17 | — |  |
| manage_ranks | flags.18?true | flags.18 | — |  |
| manage_linked_peers | flags.19?true | flags.19 | — |  |
| manage_welcome_messages | flags.20?true | flags.20 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| change_info | 0 | Controlled by `flags`; present when this bit is set. |
| post_messages | 1 | Controlled by `flags`; present when this bit is set. |
| edit_messages | 2 | Controlled by `flags`; present when this bit is set. |
| delete_messages | 3 | Controlled by `flags`; present when this bit is set. |
| ban_users | 4 | Controlled by `flags`; present when this bit is set. |
| invite_users | 5 | Controlled by `flags`; present when this bit is set. |
| pin_messages | 7 | Controlled by `flags`; present when this bit is set. |
| add_admins | 9 | Controlled by `flags`; present when this bit is set. |
| anonymous | 10 | Controlled by `flags`; present when this bit is set. |
| manage_call | 11 | Controlled by `flags`; present when this bit is set. |
| other | 12 | Controlled by `flags`; present when this bit is set. |
| manage_topics | 13 | Controlled by `flags`; present when this bit is set. |
| post_stories | 14 | Controlled by `flags`; present when this bit is set. |
| edit_stories | 15 | Controlled by `flags`; present when this bit is set. |
| delete_stories | 16 | Controlled by `flags`; present when this bit is set. |
| manage_direct_messages | 17 | Controlled by `flags`; present when this bit is set. |
| manage_ranks | 18 | Controlled by `flags`; present when this bit is set. |
| manage_linked_peers | 19 | Controlled by `flags`; present when this bit is set. |
| manage_welcome_messages | 20 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChatAdminRights
```

Public access: `miniproto.raw.types.ChatAdminRights`.

## Result family

[`ChatAdminRights`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-admin-rights.md)

## Relationships

- Result family: [`ChatAdminRights`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-admin-rights.md)
- Accepted by: [`bots.setBotBroadcastDefaultAdminRights()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-bot-broadcast-default-admin-rights.md), [`bots.setBotGroupDefaultAdminRights()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-bot-group-default-admin-rights.md), [`channels.editAdmin()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-admin.md), [`channel`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel.md), [`channelParticipantAdmin`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant-admin.md), [`channelParticipantCreator`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-participant-creator.md), [`chat`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat.md), [`community`](https://edm115.github.io/miniproto/reference/telegram/types/base/community.md), [`requestPeerTypeBroadcast`](https://edm115.github.io/miniproto/reference/telegram/types/base/request-peer-type-broadcast.md), [`requestPeerTypeChat`](https://edm115.github.io/miniproto/reference/telegram/types/base/request-peer-type-chat.md), [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
