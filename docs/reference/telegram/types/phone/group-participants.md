---
title: "phone.groupParticipants"
description: "Telegram type phone.groupParticipants returning phone.GroupParticipants."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "phone.groupParticipants"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "phone"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf47751b6"
---

## Signature

```tl
phone.groupParticipants#f47751b6 count:int participants:Vector<GroupCallParticipant> next_offset:string chats:Vector<Chat> users:Vector<User> version:int = phone.GroupParticipants;
```

## Result type

`phone.GroupParticipants`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| participants | Vector<GroupCallParticipant> | — | — |  |
| next_offset | string | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| version | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhoneGroupParticipants
```

Public access: `miniproto.raw.types.PhoneGroupParticipants`.

## Result family

[`phone.GroupParticipants`](/reference/telegram/types/results/phone-group-participants/)

## Relationships

- Result family: [`phone.GroupParticipants`](/reference/telegram/types/results/phone-group-participants/)
- Returned by: [`phone.getGroupParticipants()`](/reference/telegram/functions/phone/get-group-participants/)

[Schema sources](/reference/telegram/#provenance)
