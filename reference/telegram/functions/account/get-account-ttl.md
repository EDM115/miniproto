# account.getAccountTTL()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/get-account-ttl/

## Signature

```tl
account.getAccountTTL#08fc711d = AccountDaysTTL;
```

## Result type

`AccountDaysTTL`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import AccountGetAccountTTL
```

Public access: `miniproto.raw.functions.AccountGetAccountTTL`.

## Result family

[`AccountDaysTTL`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-days-ttl.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`AccountDaysTTL`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-days-ttl.md)
Known selected constructors: [`accountDaysTTL`](https://edm115.github.io/miniproto/reference/telegram/types/base/account-days-ttl.md)

## Related methods

[`account.setAccountTTL()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/set-account-ttl.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
