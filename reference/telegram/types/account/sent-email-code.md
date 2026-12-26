# account.sentEmailCode

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/sent-email-code/

## Signature

```tl
account.sentEmailCode#811f854f email_pattern:string length:int = account.SentEmailCode;
```

## Result type

`account.SentEmailCode`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| email_pattern | string | — | — |  |
| length | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountSentEmailCode
```

Public access: `miniproto.raw.types.AccountSentEmailCode`.

## Result family

[`account.SentEmailCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-sent-email-code.md)

## Relationships

- Result family: [`account.SentEmailCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-sent-email-code.md)
- Returned by: [`account.sendVerifyEmailCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-verify-email-code.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
