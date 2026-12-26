---
title: "contacts.topPeersDisabled"
description: "Telegram type contacts.topPeersDisabled returning contacts.TopPeers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "contacts.topPeersDisabled"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb52c939d"
---

## Signature

```tl
contacts.topPeersDisabled#b52c939d = contacts.TopPeers;
```

## Result type

`contacts.TopPeers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import ContactsTopPeersDisabled
```

Public access: `miniproto.raw.types.ContactsTopPeersDisabled`.

## Result family

[`contacts.TopPeers`](/reference/telegram/types/results/contacts-top-peers/)

## Relationships

- Result family: [`contacts.TopPeers`](/reference/telegram/types/results/contacts-top-peers/)
- Related constructors: [`contacts.topPeers`](/reference/telegram/types/contacts/top-peers/), [`contacts.topPeersNotModified`](/reference/telegram/types/contacts/top-peers-not-modified/)
- Returned by: [`contacts.getTopPeers()`](/reference/telegram/functions/contacts/get-top-peers/)

[Schema sources](/reference/telegram/#provenance)
