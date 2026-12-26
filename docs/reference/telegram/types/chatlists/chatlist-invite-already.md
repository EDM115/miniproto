---
title: "chatlists.chatlistInviteAlready"
description: "Telegram type chatlists.chatlistInviteAlready returning chatlists.ChatlistInvite."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatlists.chatlistInviteAlready"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "chatlists"
layer: 238
schema_source: "tdlib"
constructor_id: "0xfa87f659"
---

## Signature

```tl
chatlists.chatlistInviteAlready#fa87f659 filter_id:int missing_peers:Vector<Peer> already_peers:Vector<Peer> chats:Vector<Chat> users:Vector<User> = chatlists.ChatlistInvite;
```

## Result type

`chatlists.ChatlistInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| filter_id | int | — | — |  |
| missing_peers | Vector<Peer> | — | — |  |
| already_peers | Vector<Peer> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatlistsChatlistInviteAlready
```

Public access: `miniproto.raw.types.ChatlistsChatlistInviteAlready`.

## Result family

[`chatlists.ChatlistInvite`](/reference/telegram/types/results/chatlists-chatlist-invite/)

## Relationships

- Result family: [`chatlists.ChatlistInvite`](/reference/telegram/types/results/chatlists-chatlist-invite/)
- Related constructors: [`chatlists.chatlistInvite`](/reference/telegram/types/chatlists/chatlist-invite/)
- Returned by: [`chatlists.checkChatlistInvite()`](/reference/telegram/functions/chatlists/check-chatlist-invite/)

[Schema sources](/reference/telegram/#provenance)
