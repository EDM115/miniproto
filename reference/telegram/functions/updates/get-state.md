# updates.getState()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/updates/get-state/

## Signature

```tl
updates.getState#edd4882a = updates.State;
```

## Result type

`updates.State`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import UpdatesGetState
```

Public access: `miniproto.raw.functions.UpdatesGetState`.

## Result family

[`updates.State`](https://edm115.github.io/miniproto/reference/telegram/types/results/updates-state.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`updates.State`](https://edm115.github.io/miniproto/reference/telegram/types/results/updates-state.md)
Known selected constructors: [`updates.state`](https://edm115.github.io/miniproto/reference/telegram/types/updates/state.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
