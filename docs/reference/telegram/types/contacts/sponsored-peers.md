---
title: "contacts.sponsoredPeers"
description: "Telegram type contacts.sponsoredPeers returning contacts.SponsoredPeers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "contacts.sponsoredPeers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0xeb032884"
---

## Signature

```tl
contacts.sponsoredPeers#eb032884 peers:Vector<SponsoredPeer> chats:Vector<Chat> users:Vector<User> = contacts.SponsoredPeers;
```

## Result type

`contacts.SponsoredPeers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peers | Vector<SponsoredPeer> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ContactsSponsoredPeers
```

Public access: `miniproto.raw.types.ContactsSponsoredPeers`.

## Result family

[`contacts.SponsoredPeers`](/reference/telegram/types/results/contacts-sponsored-peers/)

## Relationships

- Result family: [`contacts.SponsoredPeers`](/reference/telegram/types/results/contacts-sponsored-peers/)
- Related constructors: [`contacts.sponsoredPeersEmpty`](/reference/telegram/types/contacts/sponsored-peers-empty/)
- Returned by: [`contacts.getSponsoredPeers()`](/reference/telegram/functions/contacts/get-sponsored-peers/)

[Schema sources](/reference/telegram/#provenance)
