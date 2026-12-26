---
title: "inputSecureValue"
description: "Telegram type inputSecureValue returning InputSecureValue."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputSecureValue"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xdb21d0a7"
---

## Signature

```tl
inputSecureValue#db21d0a7 flags:# type:SecureValueType data:flags.0?SecureData front_side:flags.1?InputSecureFile reverse_side:flags.2?InputSecureFile selfie:flags.3?InputSecureFile translation:flags.6?Vector<InputSecureFile> files:flags.4?Vector<InputSecureFile> plain_data:flags.5?SecurePlainData = InputSecureValue;
```

## Result type

`InputSecureValue`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| type | SecureValueType | — | — |  |
| data | flags.0?SecureData | flags.0 | — |  |
| front_side | flags.1?InputSecureFile | flags.1 | — |  |
| reverse_side | flags.2?InputSecureFile | flags.2 | — |  |
| selfie | flags.3?InputSecureFile | flags.3 | — |  |
| translation | flags.6?Vector<InputSecureFile> | flags.6 | — |  |
| files | flags.4?Vector<InputSecureFile> | flags.4 | — |  |
| plain_data | flags.5?SecurePlainData | flags.5 | — |  |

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
from miniproto.raw.types import InputSecureValue
```

Public access: `miniproto.raw.types.InputSecureValue`.

## Result family

[`InputSecureValue`](/reference/telegram/types/results/input-secure-value/)

## Relationships

- Result family: [`InputSecureValue`](/reference/telegram/types/results/input-secure-value/)
- Accepted by: [`account.saveSecureValue()`](/reference/telegram/functions/account/save-secure-value/)

[Schema sources](/reference/telegram/#provenance)
