# emailVerificationApple

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/email-verification-apple/

## Signature

```tl
emailVerificationApple#96d074fd token:string = EmailVerification;
```

## Result type

`EmailVerification`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| token | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import EmailVerificationApple
```

Public access: `miniproto.raw.types.EmailVerificationApple`.

## Result family

[`EmailVerification`](https://edm115.github.io/miniproto/reference/telegram/types/results/email-verification.md)

## Relationships

- Result family: [`EmailVerification`](https://edm115.github.io/miniproto/reference/telegram/types/results/email-verification.md)
- Related constructors: [`emailVerificationCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verification-code.md), [`emailVerificationGoogle`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verification-google.md)
- Accepted by: [`account.verifyEmail()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/verify-email.md), [`auth.signIn()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-in.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
