# contacts.search()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/contacts/search/

## Signature

```tl
contacts.search#05f58d0f flags:# broadcasts:flags.0?true bots:flags.1?true q:string limit:int = contacts.Found;
```

## Result type

`contacts.Found`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| broadcasts | flags.0?true | flags.0 | — |  |
| bots | flags.1?true | flags.1 | — |  |
| q | string | — | — |  |
| limit | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| broadcasts | 0 | Controlled by `flags`; present when this bit is set. |
| bots | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import ContactsSearch
```

Public access: `miniproto.raw.functions.ContactsSearch`.

## Result family

[`contacts.Found`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-found.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`QUERY_TOO_SHORT`](https://edm115.github.io/miniproto/reference/telegram/errors/query-too-short.md) | The query string is too short. |
| 400 | [`SEARCH_QUERY_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/search-query-empty.md) | The search query is empty. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`contacts.Found`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-found.md)
Known selected constructors: [`contacts.found`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/found.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
