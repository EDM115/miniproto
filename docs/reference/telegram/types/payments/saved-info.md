---
title: "payments.savedInfo"
description: "Telegram type payments.savedInfo returning payments.SavedInfo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.savedInfo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xfb8fe43c"
---

## Signature

```tl
payments.savedInfo#fb8fe43c flags:# has_saved_credentials:flags.1?true saved_info:flags.0?PaymentRequestedInfo = payments.SavedInfo;
```

## Result type

`payments.SavedInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| has_saved_credentials | flags.1?true | flags.1 | — |  |
| saved_info | flags.0?PaymentRequestedInfo | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| has_saved_credentials | 1 | Controlled by `flags`; present when this bit is set. |
| saved_info | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsSavedInfo
```

Public access: `miniproto.raw.types.PaymentsSavedInfo`.

## Result family

[`payments.SavedInfo`](/reference/telegram/types/results/payments-saved-info/)

## Relationships

- Result family: [`payments.SavedInfo`](/reference/telegram/types/results/payments-saved-info/)
- Returned by: [`payments.getSavedInfo()`](/reference/telegram/functions/payments/get-saved-info/)

[Schema sources](/reference/telegram/#provenance)
