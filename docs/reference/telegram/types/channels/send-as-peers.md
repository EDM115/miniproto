---
title: "channels.sendAsPeers"
description: "Telegram type channels.sendAsPeers returning channels.SendAsPeers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "channels.sendAsPeers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "channels"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf496b0c6"
---

## Signature

```tl
channels.sendAsPeers#f496b0c6 peers:Vector<SendAsPeer> chats:Vector<Chat> users:Vector<User> = channels.SendAsPeers;
```

## Result type

`channels.SendAsPeers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peers | Vector<SendAsPeer> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChannelsSendAsPeers
```

Public access: `miniproto.raw.types.ChannelsSendAsPeers`.

## Result family

[`channels.SendAsPeers`](/reference/telegram/types/results/channels-send-as-peers/)

## Relationships

- Result family: [`channels.SendAsPeers`](/reference/telegram/types/results/channels-send-as-peers/)
- Returned by: [`channels.getSendAs()`](/reference/telegram/functions/channels/get-send-as/)

[Schema sources](/reference/telegram/#provenance)
