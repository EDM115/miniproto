# auth.sentCodeTypeSmsWord

Source: https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-sms-word/

## Signature

```tl
auth.sentCodeTypeSmsWord#a416ac81 flags:# beginning:flags.0?string = auth.SentCodeType;
```

## Result type

`auth.SentCodeType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| beginning | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| beginning | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AuthSentCodeTypeSmsWord
```

Public access: `miniproto.raw.types.AuthSentCodeTypeSmsWord`.

## Result family

[`auth.SentCodeType`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code-type.md)

## Relationships

- Result family: [`auth.SentCodeType`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code-type.md)
- Related constructors: [`auth.sentCodeTypeApp`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-app.md), [`auth.sentCodeTypeCall`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-call.md), [`auth.sentCodeTypeEmailCode`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-email-code.md), [`auth.sentCodeTypeFirebaseSms`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-firebase-sms.md), [`auth.sentCodeTypeFlashCall`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-flash-call.md), [`auth.sentCodeTypeFragmentSms`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-fragment-sms.md), [`auth.sentCodeTypeMissedCall`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-missed-call.md), [`auth.sentCodeTypeSetUpEmailRequired`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-set-up-email-required.md), [`auth.sentCodeTypeSms`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-sms.md), [`auth.sentCodeTypeSmsPhrase`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-sms-phrase.md)
- Accepted by: [`auth.sentCode`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
