# contacts.getSponsoredPeers()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/contacts/get-sponsored-peers/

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

[`contacts.SponsoredPeers`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-sponsored-peers.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`SEARCH_QUERY_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/search-query-empty.md) | The search query is empty. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`contacts.SponsoredPeers`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-sponsored-peers.md)
Known selected constructors: [`contacts.sponsoredPeers`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/sponsored-peers.md), [`contacts.sponsoredPeersEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/sponsored-peers-empty.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
