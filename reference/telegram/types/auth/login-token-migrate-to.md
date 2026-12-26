# auth.loginTokenMigrateTo

Source: https://edm115.github.io/miniproto/reference/telegram/types/auth/login-token-migrate-to/

## Signature

```tl
auth.loginTokenMigrateTo#068e9916 dc_id:int token:bytes = auth.LoginToken;
```

## Result type

`auth.LoginToken`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| dc_id | int | — | — |  |
| token | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import AuthLoginTokenMigrateTo
```

Public access: `miniproto.raw.types.AuthLoginTokenMigrateTo`.

## Result family

[`auth.LoginToken`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-login-token.md)

## Relationships

- Result family: [`auth.LoginToken`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-login-token.md)
- Related constructors: [`auth.loginToken`](https://edm115.github.io/miniproto/reference/telegram/types/auth/login-token.md), [`auth.loginTokenSuccess`](https://edm115.github.io/miniproto/reference/telegram/types/auth/login-token-success.md)
- Returned by: [`auth.exportLoginToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/export-login-token.md), [`auth.importLoginToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-login-token.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
