# smsjobs.getStatus()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/smsjobs/get-status/

## Signature

```tl
smsjobs.getStatus#10a698e8 = smsjobs.Status;
```

## Result type

`smsjobs.Status`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import SmsjobsGetStatus
```

Public access: `miniproto.raw.functions.SmsjobsGetStatus`.

## Result family

[`smsjobs.Status`](https://edm115.github.io/miniproto/reference/telegram/types/results/smsjobs-status.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`NOT_JOINED`](https://edm115.github.io/miniproto/reference/telegram/errors/not-joined.md) | The current user hasn't joined the Peer-to-Peer Login Program. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`smsjobs.Status`](https://edm115.github.io/miniproto/reference/telegram/types/results/smsjobs-status.md)
Known selected constructors: [`smsjobs.status`](https://edm115.github.io/miniproto/reference/telegram/types/smsjobs/status.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
