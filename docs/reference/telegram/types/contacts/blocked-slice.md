---
title: "contacts.blockedSlice"
description: "Telegram type contacts.blockedSlice returning contacts.Blocked."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "contacts.blockedSlice"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe1664194"
---

## Signature

```tl
contacts.blockedSlice#e1664194 count:int blocked:Vector<PeerBlocked> chats:Vector<Chat> users:Vector<User> = contacts.Blocked;
```

## Result type

`contacts.Blocked`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| blocked | Vector<PeerBlocked> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ContactsBlockedSlice
```

Public access: `miniproto.raw.types.ContactsBlockedSlice`.

## Result family

[`contacts.Blocked`](/reference/telegram/types/results/contacts-blocked/)

## Relationships

- Result family: [`contacts.Blocked`](/reference/telegram/types/results/contacts-blocked/)
- Related constructors: [`contacts.blocked`](/reference/telegram/types/contacts/blocked/)
- Returned by: [`contacts.getBlocked()`](/reference/telegram/functions/contacts/get-blocked/)

[Schema sources](/reference/telegram/#provenance)
