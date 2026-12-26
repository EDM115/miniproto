# account.getSavedRingtones()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/get-saved-ringtones/

## Signature

```tl
account.getSavedRingtones#e1902288 hash:long = account.SavedRingtones;
```

## Result type

`account.SavedRingtones`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetSavedRingtones
```

Public access: `miniproto.raw.functions.AccountGetSavedRingtones`.

## Result family

[`account.SavedRingtones`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-saved-ringtones.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.SavedRingtones`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-saved-ringtones.md)
Known selected constructors: [`account.savedRingtones`](https://edm115.github.io/miniproto/reference/telegram/types/account/saved-ringtones.md), [`account.savedRingtonesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/account/saved-ringtones-not-modified.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
