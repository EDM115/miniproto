---
title: "secureValue"
description: "Telegram type secureValue returning SecureValue."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "secureValue"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x187fa0ca"
---

## Signature

```tl
secureValue#187fa0ca flags:# type:SecureValueType data:flags.0?SecureData front_side:flags.1?SecureFile reverse_side:flags.2?SecureFile selfie:flags.3?SecureFile translation:flags.6?Vector<SecureFile> files:flags.4?Vector<SecureFile> plain_data:flags.5?SecurePlainData hash:bytes = SecureValue;
```

## Result type

`SecureValue`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| type | SecureValueType | — | — |  |
| data | flags.0?SecureData | flags.0 | — |  |
| front_side | flags.1?SecureFile | flags.1 | — |  |
| reverse_side | flags.2?SecureFile | flags.2 | — |  |
| selfie | flags.3?SecureFile | flags.3 | — |  |
| translation | flags.6?Vector<SecureFile> | flags.6 | — |  |
| files | flags.4?Vector<SecureFile> | flags.4 | — |  |
| plain_data | flags.5?SecurePlainData | flags.5 | — |  |
| hash | bytes | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| data | 0 | Controlled by `flags`; present when this bit is set. |
| front_side | 1 | Controlled by `flags`; present when this bit is set. |
| reverse_side | 2 | Controlled by `flags`; present when this bit is set. |
| selfie | 3 | Controlled by `flags`; present when this bit is set. |
| translation | 6 | Controlled by `flags`; present when this bit is set. |
| files | 4 | Controlled by `flags`; present when this bit is set. |
| plain_data | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SecureValue
```

Public access: `miniproto.raw.types.SecureValue`.

## Result family

[`SecureValue`](/reference/telegram/types/results/secure-value/)

## Relationships

- Result family: [`SecureValue`](/reference/telegram/types/results/secure-value/)
- Accepted by: [`account.authorizationForm`](/reference/telegram/types/account/authorization-form/), [`messageActionSecureValuesSentMe`](/reference/telegram/types/base/message-action-secure-values-sent-me/)
- Returned by: [`account.getAllSecureValues()`](/reference/telegram/functions/account/get-all-secure-values/), [`account.getSecureValue()`](/reference/telegram/functions/account/get-secure-value/), [`account.saveSecureValue()`](/reference/telegram/functions/account/save-secure-value/)

[Schema sources](/reference/telegram/#provenance)
