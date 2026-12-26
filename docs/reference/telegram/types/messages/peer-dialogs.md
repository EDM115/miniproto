---
title: "messages.peerDialogs"
description: "Telegram type messages.peerDialogs returning messages.PeerDialogs."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.peerDialogs"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa749f3e5"
---

## Signature

```tl
messages.peerDialogs#a749f3e5 flags:# topics:flags.0?Vector<ForumTopic> dialogs:Vector<Dialog> messages:Vector<Message> chats:Vector<Chat> users:Vector<User> state:updates.State = messages.PeerDialogs;
```

## Result type

`messages.PeerDialogs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| topics | flags.0?Vector<ForumTopic> | flags.0 | — |  |
| dialogs | Vector<Dialog> | — | — |  |
| messages | Vector<Message> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| state | updates.State | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| topics | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesPeerDialogs
```

Public access: `miniproto.raw.types.MessagesPeerDialogs`.

## Result family

[`messages.PeerDialogs`](/reference/telegram/types/results/messages-peer-dialogs/)

## Relationships

- Result family: [`messages.PeerDialogs`](/reference/telegram/types/results/messages-peer-dialogs/)
- Returned by: [`messages.getPeerDialogs()`](/reference/telegram/functions/messages/get-peer-dialogs/), [`messages.getPinnedDialogs()`](/reference/telegram/functions/messages/get-pinned-dialogs/)

[Schema sources](/reference/telegram/#provenance)
