---
title: "starsRevenueStatus"
description: "Telegram type starsRevenueStatus returning StarsRevenueStatus."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starsRevenueStatus"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xfebe5491"
---

## Signature

```tl
starsRevenueStatus#febe5491 flags:# withdrawal_enabled:flags.0?true current_balance:StarsAmount available_balance:StarsAmount overall_revenue:StarsAmount next_withdrawal_at:flags.1?int = StarsRevenueStatus;
```

## Result type

`StarsRevenueStatus`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| withdrawal_enabled | flags.0?true | flags.0 | — |  |
| current_balance | StarsAmount | — | — |  |
| available_balance | StarsAmount | — | — |  |
| overall_revenue | StarsAmount | — | — |  |
| next_withdrawal_at | flags.1?int | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| withdrawal_enabled | 0 | Controlled by `flags`; present when this bit is set. |
| next_withdrawal_at | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarsRevenueStatus
```

Public access: `miniproto.raw.types.StarsRevenueStatus`.

## Result family

[`StarsRevenueStatus`](/reference/telegram/types/results/stars-revenue-status/)

## Relationships

- Result family: [`StarsRevenueStatus`](/reference/telegram/types/results/stars-revenue-status/)
- Accepted by: [`payments.starsRevenueStats`](/reference/telegram/types/payments/stars-revenue-stats/), [`updateStarsRevenueStatus`](/reference/telegram/types/base/update-stars-revenue-status/)

[Schema sources](/reference/telegram/#provenance)
