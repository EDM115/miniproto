---
title: "phone.joinAsPeers"
description: "Telegram type phone.joinAsPeers returning phone.JoinAsPeers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "phone.joinAsPeers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "phone"
layer: 238
schema_source: "tdlib"
constructor_id: "0xafe5623f"
---

## Signature

```tl
phone.joinAsPeers#afe5623f peers:Vector<Peer> chats:Vector<Chat> users:Vector<User> = phone.JoinAsPeers;
```

## Result type

`phone.JoinAsPeers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peers | Vector<Peer> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhoneJoinAsPeers
```

Public access: `miniproto.raw.types.PhoneJoinAsPeers`.

## Result family

[`phone.JoinAsPeers`](/reference/telegram/types/results/phone-join-as-peers/)

## Relationships

- Result family: [`phone.JoinAsPeers`](/reference/telegram/types/results/phone-join-as-peers/)
- Returned by: [`phone.getGroupCallJoinAs()`](/reference/telegram/functions/phone/get-group-call-join-as/)

[Schema sources](/reference/telegram/#provenance)
