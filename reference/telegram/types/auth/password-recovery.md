# auth.passwordRecovery

Source: https://edm115.github.io/miniproto/reference/telegram/types/auth/password-recovery/

## Signature

```tl
auth.passwordRecovery#137948a5 email_pattern:string = auth.PasswordRecovery;
```

## Result type

`auth.PasswordRecovery`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| email_pattern | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import AuthPasswordRecovery
```

Public access: `miniproto.raw.types.AuthPasswordRecovery`.

## Result family

[`auth.PasswordRecovery`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-password-recovery.md)

## Relationships

- Result family: [`auth.PasswordRecovery`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-password-recovery.md)
- Returned by: [`auth.requestPasswordRecovery()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/request-password-recovery.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
