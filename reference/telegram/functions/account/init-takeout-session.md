# account.initTakeoutSession()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/init-takeout-session/

## Signature

```tl
account.initTakeoutSession#8ef3eab0 flags:# contacts:flags.0?true message_users:flags.1?true message_chats:flags.2?true message_megagroups:flags.3?true message_channels:flags.4?true files:flags.5?true file_max_size:flags.5?long = account.Takeout;
```

## Result type

`account.Takeout`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| contacts | flags.0?true | flags.0 | — |  |
| message_users | flags.1?true | flags.1 | — |  |
| message_chats | flags.2?true | flags.2 | — |  |
| message_megagroups | flags.3?true | flags.3 | — |  |
| message_channels | flags.4?true | flags.4 | — |  |
| files | flags.5?true | flags.5 | — |  |
| file_max_size | flags.5?long | flags.5 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| contacts | 0 | Controlled by `flags`; present when this bit is set. |
| message_users | 1 | Controlled by `flags`; present when this bit is set. |
| message_chats | 2 | Controlled by `flags`; present when this bit is set. |
| message_megagroups | 3 | Controlled by `flags`; present when this bit is set. |
| message_channels | 4 | Controlled by `flags`; present when this bit is set. |
| files | 5 | Controlled by `flags`; present when this bit is set. |
| file_max_size | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import AccountInitTakeoutSession
```

Public access: `miniproto.raw.functions.AccountInitTakeoutSession`.

## Result family

[`account.Takeout`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-takeout.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 420 | [`TAKEOUT_INIT_DELAY_%d`](https://edm115.github.io/miniproto/reference/telegram/errors/takeout-init-delay.md) | Sorry, for security reasons, you will be able to begin downloading your data in %d seconds. We have notified all your devices about the export request to make sure it's authorized and to give you time to react if it's not. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.Takeout`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-takeout.md)
Known selected constructors: [`account.takeout`](https://edm115.github.io/miniproto/reference/telegram/types/account/takeout.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
