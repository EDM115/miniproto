# account.webAuthorizations

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/web-authorizations/

## Signature

```tl
account.webAuthorizations#ed56c9fc authorizations:Vector<WebAuthorization> users:Vector<User> = account.WebAuthorizations;
```

## Result type

`account.WebAuthorizations`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| authorizations | Vector<WebAuthorization> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountWebAuthorizations
```

Public access: `miniproto.raw.types.AccountWebAuthorizations`.

## Result family

[`account.WebAuthorizations`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-web-authorizations.md)

## Relationships

- Result family: [`account.WebAuthorizations`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-web-authorizations.md)
- Returned by: [`account.getWebAuthorizations()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-web-authorizations.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
