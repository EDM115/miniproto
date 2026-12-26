# account.emailVerifiedLogin

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/email-verified-login/

## Signature

```tl
account.emailVerifiedLogin#e1bb0d61 email:string sent_code:auth.SentCode = account.EmailVerified;
```

## Result type

`account.EmailVerified`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| email | string | — | — |  |
| sent_code | auth.SentCode | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountEmailVerifiedLogin
```

Public access: `miniproto.raw.types.AccountEmailVerifiedLogin`.

## Result family

[`account.EmailVerified`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-email-verified.md)

## Relationships

- Result family: [`account.EmailVerified`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-email-verified.md)
- Related constructors: [`account.emailVerified`](https://edm115.github.io/miniproto/reference/telegram/types/account/email-verified.md)
- Returned by: [`account.verifyEmail()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/verify-email.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
