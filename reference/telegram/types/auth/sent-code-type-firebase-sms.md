# auth.sentCodeTypeFirebaseSms

Source: https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-firebase-sms/

## Signature

```tl
auth.sentCodeTypeFirebaseSms#009fd736 flags:# nonce:flags.0?bytes play_integrity_project_id:flags.2?long play_integrity_nonce:flags.2?bytes receipt:flags.1?string push_timeout:flags.1?int length:int = auth.SentCodeType;
```

## Result type

`auth.SentCodeType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| nonce | flags.0?bytes | flags.0 | — |  |
| play_integrity_project_id | flags.2?long | flags.2 | — |  |
| play_integrity_nonce | flags.2?bytes | flags.2 | — |  |
| receipt | flags.1?string | flags.1 | — |  |
| push_timeout | flags.1?int | flags.1 | — |  |
| length | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| nonce | 0 | Controlled by `flags`; present when this bit is set. |
| play_integrity_project_id | 2 | Controlled by `flags`; present when this bit is set. |
| play_integrity_nonce | 2 | Controlled by `flags`; present when this bit is set. |
| receipt | 1 | Controlled by `flags`; present when this bit is set. |
| push_timeout | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AuthSentCodeTypeFirebaseSms
```

Public access: `miniproto.raw.types.AuthSentCodeTypeFirebaseSms`.

## Result family

[`auth.SentCodeType`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code-type.md)

## Relationships

- Result family: [`auth.SentCodeType`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code-type.md)
- Related constructors: [`auth.sentCodeTypeApp`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-app.md), [`auth.sentCodeTypeCall`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-call.md), [`auth.sentCodeTypeEmailCode`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-email-code.md), [`auth.sentCodeTypeFlashCall`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-flash-call.md), [`auth.sentCodeTypeFragmentSms`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-fragment-sms.md), [`auth.sentCodeTypeMissedCall`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-missed-call.md), [`auth.sentCodeTypeSetUpEmailRequired`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-set-up-email-required.md), [`auth.sentCodeTypeSms`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-sms.md), [`auth.sentCodeTypeSmsPhrase`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-sms-phrase.md), [`auth.sentCodeTypeSmsWord`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-type-sms-word.md)
- Accepted by: [`auth.sentCode`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
