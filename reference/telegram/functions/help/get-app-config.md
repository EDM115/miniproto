# help.getAppConfig()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/help/get-app-config/

## Signature

```tl
help.getAppConfig#61e3f854 hash:int = help.AppConfig;
```

## Result type

`help.AppConfig`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import HelpGetAppConfig
```

Public access: `miniproto.raw.functions.HelpGetAppConfig`.

## Result family

[`help.AppConfig`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-app-config.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`help.AppConfig`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-app-config.md)
Known selected constructors: [`help.appConfig`](https://edm115.github.io/miniproto/reference/telegram/types/help/app-config.md), [`help.appConfigNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/help/app-config-not-modified.md)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
