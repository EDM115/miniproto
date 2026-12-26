# auth.loginTokenSuccess

Source: https://edm115.github.io/miniproto/reference/telegram/types/auth/login-token-success/

## Signature

```tl
auth.loginTokenSuccess#390d5c5e authorization:auth.Authorization = auth.LoginToken;
```

## Result type

`auth.LoginToken`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| authorization | auth.Authorization | — | — |  |

## Python binding

```python
from miniproto.raw.types import AuthLoginTokenSuccess
```

Public access: `miniproto.raw.types.AuthLoginTokenSuccess`.

## Result family

[`auth.LoginToken`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-login-token.md)

## Relationships

- Result family: [`auth.LoginToken`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-login-token.md)
- Related constructors: [`auth.loginToken`](https://edm115.github.io/miniproto/reference/telegram/types/auth/login-token.md), [`auth.loginTokenMigrateTo`](https://edm115.github.io/miniproto/reference/telegram/types/auth/login-token-migrate-to.md)
- Returned by: [`auth.exportLoginToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/export-login-token.md), [`auth.importLoginToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-login-token.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
