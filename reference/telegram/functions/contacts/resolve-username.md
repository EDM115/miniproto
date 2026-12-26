# contacts.resolveUsername()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/contacts/resolve-username/

## Signature

```tl
contacts.resolveUsername#725afbbc flags:# username:string referer:flags.0?string = contacts.ResolvedPeer;
```

## Result type

`contacts.ResolvedPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| username | string | — | — |  |
| referer | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| referer | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import ContactsResolveUsername
```

Public access: `miniproto.raw.functions.ContactsResolveUsername`.

## Result family

[`contacts.ResolvedPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-resolved-peer.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CONNECTION_LAYER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/connection-layer-invalid.md) | Layer invalid. |
| 400 | [`STARREF_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/starref-expired.md) | The specified referral link is invalid. |
| 400 | [`USERNAME_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/username-invalid.md) | The provided username is not valid. |
| 400 | [`USERNAME_NOT_OCCUPIED`](https://edm115.github.io/miniproto/reference/telegram/errors/username-not-occupied.md) | The provided username is not occupied. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`contacts.ResolvedPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-resolved-peer.md)
Known selected constructors: [`contacts.resolvedPeer`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/resolved-peer.md)

## Related methods

[`contacts.resolvePhone()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/resolve-phone.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
