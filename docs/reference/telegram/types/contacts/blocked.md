---
title: "contacts.blocked"
description: "Telegram type contacts.blocked returning contacts.Blocked."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "contacts.blocked"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0ade1591"
---

## Signature

```tl
contacts.blocked#0ade1591 blocked:Vector<PeerBlocked> chats:Vector<Chat> users:Vector<User> = contacts.Blocked;
```

## Result type

`contacts.Blocked`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| blocked | Vector<PeerBlocked> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ContactsBlocked
```

Public access: `miniproto.raw.types.ContactsBlocked`.

## Result family

[`contacts.Blocked`](/reference/telegram/types/results/contacts-blocked/)

## Relationships

- Result family: [`contacts.Blocked`](/reference/telegram/types/results/contacts-blocked/)
- Related constructors: [`contacts.blockedSlice`](/reference/telegram/types/contacts/blocked-slice/)
- Returned by: [`contacts.getBlocked()`](/reference/telegram/functions/contacts/get-blocked/)

[Schema sources](/reference/telegram/#provenance)
