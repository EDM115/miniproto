---
title: "contacts.found"
description: "Telegram type contacts.found returning contacts.Found."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "contacts.found"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb3134d9d"
---

## Signature

```tl
contacts.found#b3134d9d my_results:Vector<Peer> results:Vector<Peer> chats:Vector<Chat> users:Vector<User> = contacts.Found;
```

## Result type

`contacts.Found`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| my_results | Vector<Peer> | — | — |  |
| results | Vector<Peer> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ContactsFound
```

Public access: `miniproto.raw.types.ContactsFound`.

## Result family

[`contacts.Found`](/reference/telegram/types/results/contacts-found/)

## Relationships

- Result family: [`contacts.Found`](/reference/telegram/types/results/contacts-found/)
- Returned by: [`contacts.search()`](/reference/telegram/functions/contacts/search/)

[Schema sources](/reference/telegram/#provenance)
