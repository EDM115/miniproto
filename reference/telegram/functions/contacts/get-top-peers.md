# contacts.getTopPeers()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/contacts/get-top-peers/

## Signature

```tl
contacts.getTopPeers#973478b6 flags:# correspondents:flags.0?true bots_pm:flags.1?true bots_inline:flags.2?true phone_calls:flags.3?true forward_users:flags.4?true forward_chats:flags.5?true groups:flags.10?true channels:flags.15?true bots_app:flags.16?true bots_guestchat:flags.17?true offset:int limit:int hash:long = contacts.TopPeers;
```

## Result type

`contacts.TopPeers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| correspondents | flags.0?true | flags.0 | — |  |
| bots_pm | flags.1?true | flags.1 | — |  |
| bots_inline | flags.2?true | flags.2 | — |  |
| phone_calls | flags.3?true | flags.3 | — |  |
| forward_users | flags.4?true | flags.4 | — |  |
| forward_chats | flags.5?true | flags.5 | — |  |
| groups | flags.10?true | flags.10 | — |  |
| channels | flags.15?true | flags.15 | — |  |
| bots_app | flags.16?true | flags.16 | — |  |
| bots_guestchat | flags.17?true | flags.17 | — |  |
| offset | int | — | — |  |
| limit | int | — | — |  |
| hash | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| correspondents | 0 | Controlled by `flags`; present when this bit is set. |
| bots_pm | 1 | Controlled by `flags`; present when this bit is set. |
| bots_inline | 2 | Controlled by `flags`; present when this bit is set. |
| phone_calls | 3 | Controlled by `flags`; present when this bit is set. |
| forward_users | 4 | Controlled by `flags`; present when this bit is set. |
| forward_chats | 5 | Controlled by `flags`; present when this bit is set. |
| groups | 10 | Controlled by `flags`; present when this bit is set. |
| channels | 15 | Controlled by `flags`; present when this bit is set. |
| bots_app | 16 | Controlled by `flags`; present when this bit is set. |
| bots_guestchat | 17 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import ContactsGetTopPeers
```

Public access: `miniproto.raw.functions.ContactsGetTopPeers`.

## Result family

[`contacts.TopPeers`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-top-peers.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`TYPES_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/types-empty.md) | No top peer type was provided. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`contacts.TopPeers`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-top-peers.md)
Known selected constructors: [`contacts.topPeers`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/top-peers.md), [`contacts.topPeersDisabled`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/top-peers-disabled.md), [`contacts.topPeersNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/top-peers-not-modified.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
