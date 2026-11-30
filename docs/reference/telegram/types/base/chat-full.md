---
title: "chatFull"
description: "Telegram type chatFull returning ChatFull."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatFull"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x2633421b"
---

## Signature

```tl
chatFull#2633421b flags:# can_set_username:flags.7?true has_scheduled:flags.8?true translations_disabled:flags.19?true has_welcome_messages:flags.21?true id:long about:string participants:ChatParticipants chat_photo:flags.2?Photo notify_settings:PeerNotifySettings exported_invite:flags.13?ExportedChatInvite bot_info:flags.3?Vector<BotInfo> pinned_msg_id:flags.6?int folder_id:flags.11?int call:flags.12?InputGroupCall ttl_period:flags.14?int groupcall_default_join_as:flags.15?Peer theme_emoticon:flags.16?string requests_pending:flags.17?int recent_requesters:flags.17?Vector<long> available_reactions:flags.18?ChatReactions reactions_limit:flags.20?int = ChatFull;
```

## Result type

`ChatFull`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| can_set_username | flags.7?true | flags.7 | — |  |
| has_scheduled | flags.8?true | flags.8 | — |  |
| translations_disabled | flags.19?true | flags.19 | — |  |
| has_welcome_messages | flags.21?true | flags.21 | — |  |
| id | long | — | — |  |
| about | string | — | — |  |
| participants | ChatParticipants | — | — |  |
| chat_photo | flags.2?Photo | flags.2 | — |  |
| notify_settings | PeerNotifySettings | — | — |  |
| exported_invite | flags.13?ExportedChatInvite | flags.13 | — |  |
| bot_info | flags.3?Vector<BotInfo> | flags.3 | — |  |
| pinned_msg_id | flags.6?int | flags.6 | — |  |
| folder_id | flags.11?int | flags.11 | — |  |
| call | flags.12?InputGroupCall | flags.12 | — |  |
| ttl_period | flags.14?int | flags.14 | — |  |
| groupcall_default_join_as | flags.15?Peer | flags.15 | — |  |
| theme_emoticon | flags.16?string | flags.16 | — |  |
| requests_pending | flags.17?int | flags.17 | — |  |
| recent_requesters | flags.17?Vector<long> | flags.17 | — |  |
| available_reactions | flags.18?ChatReactions | flags.18 | — |  |
| reactions_limit | flags.20?int | flags.20 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| can_set_username | 7 | Controlled by `flags`; present when this bit is set. |
| has_scheduled | 8 | Controlled by `flags`; present when this bit is set. |
| translations_disabled | 19 | Controlled by `flags`; present when this bit is set. |
| has_welcome_messages | 21 | Controlled by `flags`; present when this bit is set. |
| chat_photo | 2 | Controlled by `flags`; present when this bit is set. |
| exported_invite | 13 | Controlled by `flags`; present when this bit is set. |
| bot_info | 3 | Controlled by `flags`; present when this bit is set. |
| pinned_msg_id | 6 | Controlled by `flags`; present when this bit is set. |
| folder_id | 11 | Controlled by `flags`; present when this bit is set. |
| call | 12 | Controlled by `flags`; present when this bit is set. |
| ttl_period | 14 | Controlled by `flags`; present when this bit is set. |
| groupcall_default_join_as | 15 | Controlled by `flags`; present when this bit is set. |
| theme_emoticon | 16 | Controlled by `flags`; present when this bit is set. |
| requests_pending | 17 | Controlled by `flags`; present when this bit is set. |
| recent_requesters | 17 | Controlled by `flags`; present when this bit is set. |
| available_reactions | 18 | Controlled by `flags`; present when this bit is set. |
| reactions_limit | 20 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChatFull
```

Public access: `miniproto.raw.types.ChatFull`.

## Result family

[`ChatFull`](/reference/telegram/types/results/chat-full/)

## Relationships

- Result family: [`ChatFull`](/reference/telegram/types/results/chat-full/)
- Related constructors: [`channelFull`](/reference/telegram/types/base/channel-full/), [`communityFull`](/reference/telegram/types/base/community-full/)
- Accepted by: [`messages.chatFull`](/reference/telegram/types/messages/chat-full/)

[Schema sources](/reference/telegram/#provenance)
