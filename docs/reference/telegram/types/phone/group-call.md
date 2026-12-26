---
title: "phone.groupCall"
description: "Telegram type phone.groupCall returning phone.GroupCall."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "phone.groupCall"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "phone"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9e727aad"
---

## Signature

```tl
phone.groupCall#9e727aad call:GroupCall participants:Vector<GroupCallParticipant> participants_next_offset:string chats:Vector<Chat> users:Vector<User> = phone.GroupCall;
```

## Result type

`phone.GroupCall`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| call | GroupCall | — | — |  |
| participants | Vector<GroupCallParticipant> | — | — |  |
| participants_next_offset | string | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhoneGroupCall
```

Public access: `miniproto.raw.types.PhoneGroupCall`.

## Result family

[`phone.GroupCall`](/reference/telegram/types/results/phone-group-call/)

## Relationships

- Result family: [`phone.GroupCall`](/reference/telegram/types/results/phone-group-call/)
- Returned by: [`phone.getGroupCall()`](/reference/telegram/functions/phone/get-group-call/)

[Schema sources](/reference/telegram/#provenance)
