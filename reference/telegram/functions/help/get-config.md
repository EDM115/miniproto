# help.getConfig()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/help/get-config/

## Signature

```tl
help.getConfig#c4f9186b = Config;
```

## Result type

`Config`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import HelpGetConfig
```

Public access: `miniproto.raw.functions.HelpGetConfig`.

## Result family

[`Config`](https://edm115.github.io/miniproto/reference/telegram/types/results/config.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CONNECTION_API_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/connection-api-id-invalid.md) | The provided API id is invalid. |
| 400 | [`CONNECTION_APP_VERSION_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/connection-app-version-empty.md) | App version is empty. |
| 400 | [`CONNECTION_LAYER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/connection-layer-invalid.md) | Layer invalid. |
| 400 | [`DATA_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/data-invalid.md) | Encrypted data invalid. |
| 400 | [`MSG_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/msg-id-invalid.md) | Invalid message ID provided. |
| 400 | [`USERNAME_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/username-invalid.md) | The provided username is not valid. |
| 403 | [`USER_PRIVACY_RESTRICTED`](https://edm115.github.io/miniproto/reference/telegram/errors/user-privacy-restricted.md) | The user's privacy settings do not allow you to do this. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`Config`](https://edm115.github.io/miniproto/reference/telegram/types/results/config.md)
Known selected constructors: [`config`](https://edm115.github.io/miniproto/reference/telegram/types/base/config.md)

## Availability evidence

- unauthenticated allowed

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
