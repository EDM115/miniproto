# help.getSupportName()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/help/get-support-name/

## Signature

```tl
help.getSupportName#d360e72c = help.SupportName;
```

## Result type

`help.SupportName`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import HelpGetSupportName
```

Public access: `miniproto.raw.functions.HelpGetSupportName`.

## Result family

[`help.SupportName`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-support-name.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`USER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/user-invalid.md) | Invalid user provided. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 403 | [`USER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/user-invalid-403.md) | Invalid user provided. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`help.SupportName`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-support-name.md)
Known selected constructors: [`help.supportName`](https://edm115.github.io/miniproto/reference/telegram/types/help/support-name.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
