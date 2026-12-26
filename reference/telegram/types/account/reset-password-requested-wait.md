# account.resetPasswordRequestedWait

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/reset-password-requested-wait/

## Signature

```tl
account.resetPasswordRequestedWait#e9effc7d until_date:int = account.ResetPasswordResult;
```

## Result type

`account.ResetPasswordResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| until_date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountResetPasswordRequestedWait
```

Public access: `miniproto.raw.types.AccountResetPasswordRequestedWait`.

## Result family

[`account.ResetPasswordResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-reset-password-result.md)

## Relationships

- Result family: [`account.ResetPasswordResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-reset-password-result.md)
- Related constructors: [`account.resetPasswordFailedWait`](https://edm115.github.io/miniproto/reference/telegram/types/account/reset-password-failed-wait.md), [`account.resetPasswordOk`](https://edm115.github.io/miniproto/reference/telegram/types/account/reset-password-ok.md)
- Returned by: [`account.resetPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/reset-password.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
