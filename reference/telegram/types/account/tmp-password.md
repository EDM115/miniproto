# account.tmpPassword

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/tmp-password/

## Signature

```tl
account.tmpPassword#db64fd34 tmp_password:bytes valid_until:int = account.TmpPassword;
```

## Result type

`account.TmpPassword`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| tmp_password | bytes | — | — |  |
| valid_until | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountTmpPassword
```

Public access: `miniproto.raw.types.AccountTmpPassword`.

## Result family

[`account.TmpPassword`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-tmp-password.md)

## Relationships

- Result family: [`account.TmpPassword`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-tmp-password.md)
- Returned by: [`account.getTmpPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-tmp-password.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
