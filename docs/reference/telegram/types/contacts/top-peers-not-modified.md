---
title: "contacts.topPeersNotModified"
description: "Telegram type contacts.topPeersNotModified returning contacts.TopPeers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "contacts.topPeersNotModified"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0xde266ef5"
---

## Signature

```tl
contacts.topPeersNotModified#de266ef5 = contacts.TopPeers;
```

## Result type

`contacts.TopPeers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import ContactsTopPeersNotModified
```

Public access: `miniproto.raw.types.ContactsTopPeersNotModified`.

## Result family

[`contacts.TopPeers`](/reference/telegram/types/results/contacts-top-peers/)

## Relationships

- Result family: [`contacts.TopPeers`](/reference/telegram/types/results/contacts-top-peers/)
- Related constructors: [`contacts.topPeers`](/reference/telegram/types/contacts/top-peers/), [`contacts.topPeersDisabled`](/reference/telegram/types/contacts/top-peers-disabled/)
- Returned by: [`contacts.getTopPeers()`](/reference/telegram/functions/contacts/get-top-peers/)

[Schema sources](/reference/telegram/#provenance)
