---
title: "contacts.getSponsoredPeers"
description: "Telegram function contacts.getSponsoredPeers() returning contacts.SponsoredPeers."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "contacts.getSponsoredPeers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb6c8c393"
---

## Signature

```tl
contacts.getSponsoredPeers#b6c8c393 q:string = contacts.SponsoredPeers;
```

## Result type

`contacts.SponsoredPeers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| q | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import ContactsGetSponsoredPeers
```

Public access: `miniproto.raw.functions.ContactsGetSponsoredPeers`.

## Result family

[`contacts.SponsoredPeers`](/reference/telegram/types/results/contacts-sponsored-peers/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`SEARCH_QUERY_EMPTY`](/reference/telegram/errors/search-query-empty/) | The search query is empty. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`contacts.SponsoredPeers`](/reference/telegram/types/results/contacts-sponsored-peers/)
Known selected constructors: [`contacts.sponsoredPeers`](/reference/telegram/types/contacts/sponsored-peers/), [`contacts.sponsoredPeersEmpty`](/reference/telegram/types/contacts/sponsored-peers-empty/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
