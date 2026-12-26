---
title: "starRefProgram"
description: "Telegram type starRefProgram returning StarRefProgram."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starRefProgram"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xdd0c66f2"
---

## Signature

```tl
starRefProgram#dd0c66f2 flags:# bot_id:long commission_permille:int duration_months:flags.0?int end_date:flags.1?int daily_revenue_per_user:flags.2?StarsAmount = StarRefProgram;
```

## Result type

`StarRefProgram`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| bot_id | long | — | — |  |
| commission_permille | int | — | — |  |
| duration_months | flags.0?int | flags.0 | — |  |
| end_date | flags.1?int | flags.1 | — |  |
| daily_revenue_per_user | flags.2?StarsAmount | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| duration_months | 0 | Controlled by `flags`; present when this bit is set. |
| end_date | 1 | Controlled by `flags`; present when this bit is set. |
| daily_revenue_per_user | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarRefProgram
```

Public access: `miniproto.raw.types.StarRefProgram`.

## Result family

[`StarRefProgram`](/reference/telegram/types/results/star-ref-program/)

## Relationships

- Result family: [`StarRefProgram`](/reference/telegram/types/results/star-ref-program/)
- Accepted by: [`payments.suggestedStarRefBots`](/reference/telegram/types/payments/suggested-star-ref-bots/), [`userFull`](/reference/telegram/types/base/user-full/)
- Returned by: [`bots.updateStarRefProgram()`](/reference/telegram/functions/bots/update-star-ref-program/)

[Schema sources](/reference/telegram/#provenance)
