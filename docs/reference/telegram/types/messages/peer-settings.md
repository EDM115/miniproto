---
title: "messages.peerSettings"
description: "Telegram type messages.peerSettings returning messages.PeerSettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.peerSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x6880b94d"
---

## Signature

```tl
messages.peerSettings#6880b94d settings:PeerSettings chats:Vector<Chat> users:Vector<User> = messages.PeerSettings;
```

## Result type

`messages.PeerSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| settings | PeerSettings | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesPeerSettings
```

Public access: `miniproto.raw.types.MessagesPeerSettings`.

## Result family

[`messages.PeerSettings`](/reference/telegram/types/results/messages-peer-settings/)

## Relationships

- Result family: [`messages.PeerSettings`](/reference/telegram/types/results/messages-peer-settings/)
- Returned by: [`messages.getPeerSettings()`](/reference/telegram/functions/messages/get-peer-settings/)

[Schema sources](/reference/telegram/#provenance)
