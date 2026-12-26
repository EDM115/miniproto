---
title: "payments.validatedRequestedInfo"
description: "Telegram type payments.validatedRequestedInfo returning payments.ValidatedRequestedInfo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.validatedRequestedInfo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xd1451883"
---

## Signature

```tl
payments.validatedRequestedInfo#d1451883 flags:# id:flags.0?string shipping_options:flags.1?Vector<ShippingOption> = payments.ValidatedRequestedInfo;
```

## Result type

`payments.ValidatedRequestedInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | flags.0?string | flags.0 | — |  |
| shipping_options | flags.1?Vector<ShippingOption> | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| id | 0 | Controlled by `flags`; present when this bit is set. |
| shipping_options | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsValidatedRequestedInfo
```

Public access: `miniproto.raw.types.PaymentsValidatedRequestedInfo`.

## Result family

[`payments.ValidatedRequestedInfo`](/reference/telegram/types/results/payments-validated-requested-info/)

## Relationships

- Result family: [`payments.ValidatedRequestedInfo`](/reference/telegram/types/results/payments-validated-requested-info/)
- Returned by: [`payments.validateRequestedInfo()`](/reference/telegram/functions/payments/validate-requested-info/)

[Schema sources](/reference/telegram/#provenance)
