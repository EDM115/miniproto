---
title: "contacts.topPeers"
description: "Telegram type contacts.topPeers returning contacts.TopPeers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "contacts.topPeers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0x70b772a8"
---

## Signature

```tl
contacts.topPeers#70b772a8 categories:Vector<TopPeerCategoryPeers> chats:Vector<Chat> users:Vector<User> = contacts.TopPeers;
```

## Result type

`contacts.TopPeers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| categories | Vector<TopPeerCategoryPeers> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ContactsTopPeers
```

Public access: `miniproto.raw.types.ContactsTopPeers`.

## Result family

[`contacts.TopPeers`](/reference/telegram/types/results/contacts-top-peers/)

## Relationships

- Result family: [`contacts.TopPeers`](/reference/telegram/types/results/contacts-top-peers/)
- Related constructors: [`contacts.topPeersDisabled`](/reference/telegram/types/contacts/top-peers-disabled/), [`contacts.topPeersNotModified`](/reference/telegram/types/contacts/top-peers-not-modified/)
- Returned by: [`contacts.getTopPeers()`](/reference/telegram/functions/contacts/get-top-peers/)

[Schema sources](/reference/telegram/#provenance)
