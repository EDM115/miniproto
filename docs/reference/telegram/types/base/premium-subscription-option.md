---
title: "premiumSubscriptionOption"
description: "Telegram type premiumSubscriptionOption returning PremiumSubscriptionOption."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "premiumSubscriptionOption"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x5f2d1df2"
---

## Signature

```tl
premiumSubscriptionOption#5f2d1df2 flags:# current:flags.1?true can_purchase_upgrade:flags.2?true transaction:flags.3?string months:int currency:string amount:long bot_url:string store_product:flags.0?string = PremiumSubscriptionOption;
```

## Result type

`PremiumSubscriptionOption`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| current | flags.1?true | flags.1 | — |  |
| can_purchase_upgrade | flags.2?true | flags.2 | — |  |
| transaction | flags.3?string | flags.3 | — |  |
| months | int | — | — |  |
| currency | string | — | — |  |
| amount | long | — | — |  |
| bot_url | string | — | — |  |
| store_product | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| current | 1 | Controlled by `flags`; present when this bit is set. |
| can_purchase_upgrade | 2 | Controlled by `flags`; present when this bit is set. |
| transaction | 3 | Controlled by `flags`; present when this bit is set. |
| store_product | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PremiumSubscriptionOption
```

Public access: `miniproto.raw.types.PremiumSubscriptionOption`.

## Result family

[`PremiumSubscriptionOption`](/reference/telegram/types/results/premium-subscription-option/)

## Relationships

- Result family: [`PremiumSubscriptionOption`](/reference/telegram/types/results/premium-subscription-option/)
- Accepted by: [`help.premiumPromo`](/reference/telegram/types/help/premium-promo/)

[Schema sources](/reference/telegram/#provenance)
