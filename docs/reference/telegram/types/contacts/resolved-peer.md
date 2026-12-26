---
title: "contacts.resolvedPeer"
description: "Telegram type contacts.resolvedPeer returning contacts.ResolvedPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "contacts.resolvedPeer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0x7f077ad9"
---

## Signature

```tl
contacts.resolvedPeer#7f077ad9 peer:Peer chats:Vector<Chat> users:Vector<User> = contacts.ResolvedPeer;
```

## Result type

`contacts.ResolvedPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ContactsResolvedPeer
```

Public access: `miniproto.raw.types.ContactsResolvedPeer`.

## Result family

[`contacts.ResolvedPeer`](/reference/telegram/types/results/contacts-resolved-peer/)

## Relationships

- Result family: [`contacts.ResolvedPeer`](/reference/telegram/types/results/contacts-resolved-peer/)
- Returned by: [`contacts.resolvePhone()`](/reference/telegram/functions/contacts/resolve-phone/), [`contacts.resolveUsername()`](/reference/telegram/functions/contacts/resolve-username/)

[Schema sources](/reference/telegram/#provenance)
