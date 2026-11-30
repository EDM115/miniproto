---
title: "auth.sentCodeTypeFirebaseSms"
description: "Telegram type auth.sentCodeTypeFirebaseSms returning auth.SentCodeType."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "auth.sentCodeTypeFirebaseSms"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 234
schema_source: "tdlib"
constructor_id: "0x009fd736"
---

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

[`auth.SentCodeType`](/reference/telegram/types/results/auth-sent-code-type/)

## Relationships

- Result family: [`auth.SentCodeType`](/reference/telegram/types/results/auth-sent-code-type/)
- Related constructors: [`auth.sentCodeTypeApp`](/reference/telegram/types/auth/sent-code-type-app/), [`auth.sentCodeTypeCall`](/reference/telegram/types/auth/sent-code-type-call/), [`auth.sentCodeTypeEmailCode`](/reference/telegram/types/auth/sent-code-type-email-code/), [`auth.sentCodeTypeFlashCall`](/reference/telegram/types/auth/sent-code-type-flash-call/), [`auth.sentCodeTypeFragmentSms`](/reference/telegram/types/auth/sent-code-type-fragment-sms/), [`auth.sentCodeTypeMissedCall`](/reference/telegram/types/auth/sent-code-type-missed-call/), [`auth.sentCodeTypeSetUpEmailRequired`](/reference/telegram/types/auth/sent-code-type-set-up-email-required/), [`auth.sentCodeTypeSms`](/reference/telegram/types/auth/sent-code-type-sms/), [`auth.sentCodeTypeSmsPhrase`](/reference/telegram/types/auth/sent-code-type-sms-phrase/), [`auth.sentCodeTypeSmsWord`](/reference/telegram/types/auth/sent-code-type-sms-word/)
- Accepted by: [`auth.sentCode`](/reference/telegram/types/auth/sent-code/)

[Schema sources](/reference/telegram/#provenance)
