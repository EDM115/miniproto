# account.authorizations

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/authorizations/

## Signature

```tl
account.authorizations#4bff8ea0 authorization_ttl_days:int authorizations:Vector<Authorization> = account.Authorizations;
```

## Result type

`account.Authorizations`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| authorization_ttl_days | int | — | — |  |
| authorizations | Vector<Authorization> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountAuthorizations
```

Public access: `miniproto.raw.types.AccountAuthorizations`.

## Result family

[`account.Authorizations`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-authorizations.md)

## Relationships

- Result family: [`account.Authorizations`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-authorizations.md)
- Returned by: [`account.getAuthorizations()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-authorizations.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
