---
title: "chatlists.chatlistInvite"
description: "Telegram type chatlists.chatlistInvite returning chatlists.ChatlistInvite."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatlists.chatlistInvite"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "chatlists"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf10ece2f"
---

## Signature

```tl
chatlists.chatlistInvite#f10ece2f flags:# title_noanimate:flags.1?true title:TextWithEntities emoticon:flags.0?string peers:Vector<Peer> chats:Vector<Chat> users:Vector<User> = chatlists.ChatlistInvite;
```

## Result type

`chatlists.ChatlistInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| title_noanimate | flags.1?true | flags.1 | — |  |
| title | TextWithEntities | — | — |  |
| emoticon | flags.0?string | flags.0 | — |  |
| peers | Vector<Peer> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| title_noanimate | 1 | Controlled by `flags`; present when this bit is set. |
| emoticon | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChatlistsChatlistInvite
```

Public access: `miniproto.raw.types.ChatlistsChatlistInvite`.

## Result family

[`chatlists.ChatlistInvite`](/reference/telegram/types/results/chatlists-chatlist-invite/)

## Relationships

- Result family: [`chatlists.ChatlistInvite`](/reference/telegram/types/results/chatlists-chatlist-invite/)
- Related constructors: [`chatlists.chatlistInviteAlready`](/reference/telegram/types/chatlists/chatlist-invite-already/)
- Returned by: [`chatlists.checkChatlistInvite()`](/reference/telegram/functions/chatlists/check-chatlist-invite/)

[Schema sources](/reference/telegram/#provenance)
