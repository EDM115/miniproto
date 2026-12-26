# messages.getDhConfig()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-dh-config/

## Signature

```tl
messages.getDhConfig#26cf8950 version:int random_length:int = messages.DhConfig;
```

## Result type

`messages.DhConfig`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| version | int | — | — |  |
| random_length | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetDhConfig
```

Public access: `miniproto.raw.functions.MessagesGetDhConfig`.

## Result family

[`messages.DhConfig`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-dh-config.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`RANDOM_LENGTH_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/random-length-invalid.md) | Random length invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.DhConfig`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-dh-config.md)
Known selected constructors: [`messages.dhConfig`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dh-config.md), [`messages.dhConfigNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dh-config-not-modified.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
