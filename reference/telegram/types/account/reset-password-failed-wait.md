# account.resetPasswordFailedWait

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/reset-password-failed-wait/

## Signature

```tl
account.resetPasswordFailedWait#e3779861 retry_date:int = account.ResetPasswordResult;
```

## Result type

`account.ResetPasswordResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| retry_date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountResetPasswordFailedWait
```

Public access: `miniproto.raw.types.AccountResetPasswordFailedWait`.

## Result family

[`account.ResetPasswordResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-reset-password-result.md)

## Relationships

- Result family: [`account.ResetPasswordResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-reset-password-result.md)
- Related constructors: [`account.resetPasswordOk`](https://edm115.github.io/miniproto/reference/telegram/types/account/reset-password-ok.md), [`account.resetPasswordRequestedWait`](https://edm115.github.io/miniproto/reference/telegram/types/account/reset-password-requested-wait.md)
- Returned by: [`account.resetPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/reset-password.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
