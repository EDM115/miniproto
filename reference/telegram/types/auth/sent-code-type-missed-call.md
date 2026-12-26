# auth.sentCodeTypeMissedCall

Source: https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-missed-call/

## Signature

```tl
auth.sentCodeTypeMissedCall#82006484 prefix:string length:int = auth.SentCodeType;
```

## Result type

`auth.SentCodeType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| prefix | string | — | — |  |
| length | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import AuthSentCodeTypeMissedCall
```

Public access: `miniproto.raw.types.AuthSentCodeTypeMissedCall`.

## Result family

[`auth.SentCodeType`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code-type.md)

## Relationships

- Result family: [`auth.SentCodeType`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code-type.md)
- Related constructors: [`auth.sentCodeTypeApp`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-app.md), [`auth.sentCodeTypeCall`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-call.md), [`auth.sentCodeTypeEmailCode`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-email-code.md), [`auth.sentCodeTypeFirebaseSms`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-firebase-sms.md), [`auth.sentCodeTypeFlashCall`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-flash-call.md), [`auth.sentCodeTypeFragmentSms`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-fragment-sms.md), [`auth.sentCodeTypeSetUpEmailRequired`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-set-up-email-required.md), [`auth.sentCodeTypeSms`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-sms.md), [`auth.sentCodeTypeSmsPhrase`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-sms-phrase.md), [`auth.sentCodeTypeSmsWord`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-sms-word.md)
- Accepted by: [`auth.sentCode`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
