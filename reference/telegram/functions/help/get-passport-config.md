# help.getPassportConfig()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/help/get-passport-config/

## Signature

```tl
help.getPassportConfig#c661ad08 hash:int = help.PassportConfig;
```

## Result type

`help.PassportConfig`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import HelpGetPassportConfig
```

Public access: `miniproto.raw.functions.HelpGetPassportConfig`.

## Result family

[`help.PassportConfig`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-passport-config.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`help.PassportConfig`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-passport-config.md)
Known selected constructors: [`help.passportConfig`](https://edm115.github.io/miniproto/reference/telegram/types/help/passport-config.md), [`help.passportConfigNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/help/passport-config-not-modified.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
