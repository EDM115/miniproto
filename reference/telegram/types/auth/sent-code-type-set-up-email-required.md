# auth.sentCodeTypeSetUpEmailRequired

Source: https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-set-up-email-required/

## Signature

```tl
auth.sentCodeTypeSetUpEmailRequired#a5491dea flags:# apple_signin_allowed:flags.0?true google_signin_allowed:flags.1?true = auth.SentCodeType;
```

## Result type

`auth.SentCodeType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| apple_signin_allowed | flags.0?true | flags.0 | — |  |
| google_signin_allowed | flags.1?true | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| apple_signin_allowed | 0 | Controlled by `flags`; present when this bit is set. |
| google_signin_allowed | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AuthSentCodeTypeSetUpEmailRequired
```

Public access: `miniproto.raw.types.AuthSentCodeTypeSetUpEmailRequired`.

## Result family

[`auth.SentCodeType`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code-type.md)

## Relationships

- Result family: [`auth.SentCodeType`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code-type.md)
- Related constructors: [`auth.sentCodeTypeApp`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-app.md), [`auth.sentCodeTypeCall`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-call.md), [`auth.sentCodeTypeEmailCode`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-email-code.md), [`auth.sentCodeTypeFirebaseSms`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-firebase-sms.md), [`auth.sentCodeTypeFlashCall`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-flash-call.md), [`auth.sentCodeTypeFragmentSms`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-fragment-sms.md), [`auth.sentCodeTypeMissedCall`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-missed-call.md), [`auth.sentCodeTypeSms`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-sms.md), [`auth.sentCodeTypeSmsPhrase`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-sms-phrase.md), [`auth.sentCodeTypeSmsWord`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-sms-word.md)
- Accepted by: [`auth.sentCode`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
