# account.emailVerified

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/email-verified/

## Signature

```tl
account.emailVerified#2b96cd1b email:string = account.EmailVerified;
```

## Result type

`account.EmailVerified`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| email | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountEmailVerified
```

Public access: `miniproto.raw.types.AccountEmailVerified`.

## Result family

[`account.EmailVerified`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-email-verified.md)

## Relationships

- Result family: [`account.EmailVerified`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-email-verified.md)
- Related constructors: [`account.emailVerifiedLogin`](https://edm115.github.io/miniproto/reference/telegram/types/account/email-verified-login.md)
- Returned by: [`account.verifyEmail()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/verify-email.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
