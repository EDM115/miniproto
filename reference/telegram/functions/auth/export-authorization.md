# auth.exportAuthorization()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/auth/export-authorization/

## Signature

```tl
auth.exportAuthorization#e5bfffcd dc_id:int = auth.ExportedAuthorization;
```

## Result type

`auth.ExportedAuthorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| dc_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AuthExportAuthorization
```

Public access: `miniproto.raw.functions.AuthExportAuthorization`.

## Result family

[`auth.ExportedAuthorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-exported-authorization.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`DC_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/dc-id-invalid.md) | The provided DC ID is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.ExportedAuthorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-exported-authorization.md)
Known selected constructors: [`auth.exportedAuthorization`](https://edm115.github.io/miniproto/reference/telegram/types/auth/exported-authorization.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
