---
title: "phone.groupCallStars"
description: "Telegram type phone.groupCallStars returning phone.GroupCallStars."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "phone.groupCallStars"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "phone"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9d1dbd26"
---

## Signature

```tl
phone.groupCallStars#9d1dbd26 total_stars:long top_donors:Vector<GroupCallDonor> chats:Vector<Chat> users:Vector<User> = phone.GroupCallStars;
```

## Result type

`phone.GroupCallStars`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| total_stars | long | — | — |  |
| top_donors | Vector<GroupCallDonor> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhoneGroupCallStars
```

Public access: `miniproto.raw.types.PhoneGroupCallStars`.

## Result family

[`phone.GroupCallStars`](/reference/telegram/types/results/phone-group-call-stars/)

## Relationships

- Result family: [`phone.GroupCallStars`](/reference/telegram/types/results/phone-group-call-stars/)
- Returned by: [`phone.getGroupCallStars()`](/reference/telegram/functions/phone/get-group-call-stars/)

[Schema sources](/reference/telegram/#provenance)
