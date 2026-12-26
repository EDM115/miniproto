# accountDaysTTL

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/account-days-ttl/

## Signature

```tl
accountDaysTTL#b8d0afdf days:int = AccountDaysTTL;
```

## Result type

`AccountDaysTTL`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| days | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountDaysTTL
```

Public access: `miniproto.raw.types.AccountDaysTTL`.

## Result family

[`AccountDaysTTL`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-days-ttl.md)

## Relationships

- Result family: [`AccountDaysTTL`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-days-ttl.md)
- Accepted by: [`account.setAccountTTL()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/set-account-ttl.md)
- Returned by: [`account.getAccountTTL()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-account-ttl.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
