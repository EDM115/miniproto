# account.setReactionsNotifySettings()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/set-reactions-notify-settings/

## Signature

```tl
account.setReactionsNotifySettings#316ce548 settings:ReactionsNotifySettings = ReactionsNotifySettings;
```

## Result type

`ReactionsNotifySettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| settings | ReactionsNotifySettings | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountSetReactionsNotifySettings
```

Public access: `miniproto.raw.functions.AccountSetReactionsNotifySettings`.

## Result family

[`ReactionsNotifySettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/reactions-notify-settings.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`ReactionsNotifySettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/reactions-notify-settings.md)
Known selected constructors: [`reactionsNotifySettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/reactions-notify-settings.md)

## Returned types

[`ReactionsNotifySettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/reactions-notify-settings.md)
Known selected constructors: [`reactionsNotifySettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/reactions-notify-settings.md)

## Related methods

[`account.getReactionsNotifySettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-reactions-notify-settings.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
