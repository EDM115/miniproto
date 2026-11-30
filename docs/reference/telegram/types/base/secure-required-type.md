---
title: "secureRequiredType"
description: "Telegram type secureRequiredType returning SecureRequiredType."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "secureRequiredType"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x829d99da"
---

## Signature

```tl
secureRequiredType#829d99da flags:# native_names:flags.0?true selfie_required:flags.1?true translation_required:flags.2?true type:SecureValueType = SecureRequiredType;
```

## Result type

`SecureRequiredType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| native_names | flags.0?true | flags.0 | — |  |
| selfie_required | flags.1?true | flags.1 | — |  |
| translation_required | flags.2?true | flags.2 | — |  |
| type | SecureValueType | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| native_names | 0 | Controlled by `flags`; present when this bit is set. |
| selfie_required | 1 | Controlled by `flags`; present when this bit is set. |
| translation_required | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SecureRequiredType
```

Public access: `miniproto.raw.types.SecureRequiredType`.

## Result family

[`SecureRequiredType`](/reference/telegram/types/results/secure-required-type/)

## Relationships

- Result family: [`SecureRequiredType`](/reference/telegram/types/results/secure-required-type/)
- Related constructors: [`secureRequiredTypeOneOf`](/reference/telegram/types/base/secure-required-type-one-of/)
- Accepted by: [`account.authorizationForm`](/reference/telegram/types/account/authorization-form/), [`secureRequiredTypeOneOf`](/reference/telegram/types/base/secure-required-type-one-of/)

[Schema sources](/reference/telegram/#provenance)
