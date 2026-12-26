# account.passkeys

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/passkeys/

## Signature

```tl
account.passkeys#f8e0aa1c passkeys:Vector<Passkey> = account.Passkeys;
```

## Result type

`account.Passkeys`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| passkeys | Vector<Passkey> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountPasskeys
```

Public access: `miniproto.raw.types.AccountPasskeys`.

## Result family

[`account.Passkeys`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-passkeys.md)

## Relationships

- Result family: [`account.Passkeys`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-passkeys.md)
- Returned by: [`account.getPasskeys()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-passkeys.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
