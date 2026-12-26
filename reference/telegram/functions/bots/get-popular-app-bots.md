# bots.getPopularAppBots()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-popular-app-bots/

## Signature

```tl
bots.getPopularAppBots#c2510192 offset:string limit:int = bots.PopularAppBots;
```

## Result type

`bots.PopularAppBots`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| offset | string | — | — |  |
| limit | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import BotsGetPopularAppBots
```

Public access: `miniproto.raw.functions.BotsGetPopularAppBots`.

## Result family

[`bots.PopularAppBots`](https://edm115.github.io/miniproto/reference/telegram/types/results/bots-popular-app-bots.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`bots.PopularAppBots`](https://edm115.github.io/miniproto/reference/telegram/types/results/bots-popular-app-bots.md)
Known selected constructors: [`bots.popularAppBots`](https://edm115.github.io/miniproto/reference/telegram/types/bots/popular-app-bots.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
