---
title: "premiumGiftCodeOption"
description: "Telegram type premiumGiftCodeOption returning PremiumGiftCodeOption."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "premiumGiftCodeOption"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x257e962b"
---

## Signature

```tl
premiumGiftCodeOption#257e962b flags:# users:int months:int store_product:flags.0?string store_quantity:flags.1?int currency:string amount:long = PremiumGiftCodeOption;
```

## Result type

`PremiumGiftCodeOption`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| users | int | — | — |  |
| months | int | — | — |  |
| store_product | flags.0?string | flags.0 | — |  |
| store_quantity | flags.1?int | flags.1 | — |  |
| currency | string | — | — |  |
| amount | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| store_product | 0 | Controlled by `flags`; present when this bit is set. |
| store_quantity | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PremiumGiftCodeOption
```

Public access: `miniproto.raw.types.PremiumGiftCodeOption`.

## Result family

[`PremiumGiftCodeOption`](/reference/telegram/types/results/premium-gift-code-option/)

## Relationships

- Result family: [`PremiumGiftCodeOption`](/reference/telegram/types/results/premium-gift-code-option/)
- Accepted by: [`inputInvoicePremiumGiftCode`](/reference/telegram/types/base/input-invoice-premium-gift-code/)
- Returned by: [`payments.getPremiumGiftCodeOptions()`](/reference/telegram/functions/payments/get-premium-gift-code-options/)

[Schema sources](/reference/telegram/#provenance)
