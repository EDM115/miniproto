# emailVerificationGoogle

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/email-verification-google/

## Signature

```tl
emailVerificationGoogle#db909ec2 token:string = EmailVerification;
```

## Result type

`EmailVerification`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| token | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import EmailVerificationGoogle
```

Public access: `miniproto.raw.types.EmailVerificationGoogle`.

## Result family

[`EmailVerification`](https://edm115.github.io/miniproto/reference/telegram/types/results/email-verification.md)

## Relationships

- Result family: [`EmailVerification`](https://edm115.github.io/miniproto/reference/telegram/types/results/email-verification.md)
- Related constructors: [`emailVerificationApple`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verification-apple.md), [`emailVerificationCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verification-code.md)
- Accepted by: [`account.verifyEmail()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/verify-email.md), [`auth.signIn()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-in.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
