# auth.loginToken

Source: https://edm115.github.io/miniproto/reference/telegram/types/auth/login-token/

## Signature

```tl
auth.loginToken#629f1980 expires:int token:bytes = auth.LoginToken;
```

## Result type

`auth.LoginToken`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| expires | int | — | — |  |
| token | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import AuthLoginToken
```

Public access: `miniproto.raw.types.AuthLoginToken`.

## Result family

[`auth.LoginToken`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-login-token.md)

## Relationships

- Result family: [`auth.LoginToken`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-login-token.md)
- Related constructors: [`auth.loginTokenMigrateTo`](https://edm115.github.io/miniproto/reference/telegram/types/auth/login-token-migrate-to.md), [`auth.loginTokenSuccess`](https://edm115.github.io/miniproto/reference/telegram/types/auth/login-token-success.md)
- Returned by: [`auth.exportLoginToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/export-login-token.md), [`auth.importLoginToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-login-token.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
