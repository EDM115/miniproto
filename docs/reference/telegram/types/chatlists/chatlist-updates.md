---
title: "chatlists.chatlistUpdates"
description: "Telegram type chatlists.chatlistUpdates returning chatlists.ChatlistUpdates."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatlists.chatlistUpdates"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "chatlists"
layer: 238
schema_source: "tdlib"
constructor_id: "0x93bd878d"
---

## Signature

```tl
chatlists.chatlistUpdates#93bd878d missing_peers:Vector<Peer> chats:Vector<Chat> users:Vector<User> = chatlists.ChatlistUpdates;
```

## Result type

`chatlists.ChatlistUpdates`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| missing_peers | Vector<Peer> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatlistsChatlistUpdates
```

Public access: `miniproto.raw.types.ChatlistsChatlistUpdates`.

## Result family

[`chatlists.ChatlistUpdates`](/reference/telegram/types/results/chatlists-chatlist-updates/)

## Relationships

- Result family: [`chatlists.ChatlistUpdates`](/reference/telegram/types/results/chatlists-chatlist-updates/)
- Returned by: [`chatlists.getChatlistUpdates()`](/reference/telegram/functions/chatlists/get-chatlist-updates/)

[Schema sources](/reference/telegram/#provenance)
