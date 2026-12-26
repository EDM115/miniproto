# contacts.getBlocked()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/contacts/get-blocked/

## Signature

```tl
contacts.getBlocked#9a868f80 flags:# my_stories_from:flags.0?true offset:int limit:int = contacts.Blocked;
```

## Result type

`contacts.Blocked`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| my_stories_from | flags.0?true | flags.0 | — |  |
| offset | int | — | — |  |
| limit | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| my_stories_from | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import ContactsGetBlocked
```

Public access: `miniproto.raw.functions.ContactsGetBlocked`.

## Result family

[`contacts.Blocked`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-blocked.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`contacts.Blocked`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-blocked.md)
Known selected constructors: [`contacts.blocked`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/blocked.md), [`contacts.blockedSlice`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/blocked-slice.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
