---
title: "payments.suggestedStarRefBots"
description: "Telegram type payments.suggestedStarRefBots returning payments.SuggestedStarRefBots."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.suggestedStarRefBots"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb4d5d859"
---

## Signature

```tl
payments.suggestedStarRefBots#b4d5d859 flags:# count:int suggested_bots:Vector<StarRefProgram> users:Vector<User> next_offset:flags.0?string = payments.SuggestedStarRefBots;
```

## Result type

`payments.SuggestedStarRefBots`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| suggested_bots | Vector<StarRefProgram> | — | — |  |
| users | Vector<User> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsSuggestedStarRefBots
```

Public access: `miniproto.raw.types.PaymentsSuggestedStarRefBots`.

## Result family

[`payments.SuggestedStarRefBots`](/reference/telegram/types/results/payments-suggested-star-ref-bots/)

## Relationships

- Result family: [`payments.SuggestedStarRefBots`](/reference/telegram/types/results/payments-suggested-star-ref-bots/)
- Returned by: [`payments.getSuggestedStarRefBots()`](/reference/telegram/functions/payments/get-suggested-star-ref-bots/)

[Schema sources](/reference/telegram/#provenance)
