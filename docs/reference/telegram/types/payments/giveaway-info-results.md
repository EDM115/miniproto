---
title: "payments.giveawayInfoResults"
description: "Telegram type payments.giveawayInfoResults returning payments.GiveawayInfo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.giveawayInfoResults"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe175e66f"
---

## Signature

```tl
payments.giveawayInfoResults#e175e66f flags:# winner:flags.0?true refunded:flags.1?true start_date:int gift_code_slug:flags.3?string stars_prize:flags.4?long finish_date:int winners_count:int activated_count:flags.2?int = payments.GiveawayInfo;
```

## Result type

`payments.GiveawayInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| winner | flags.0?true | flags.0 | — |  |
| refunded | flags.1?true | flags.1 | — |  |
| start_date | int | — | — |  |
| gift_code_slug | flags.3?string | flags.3 | — |  |
| stars_prize | flags.4?long | flags.4 | — |  |
| finish_date | int | — | — |  |
| winners_count | int | — | — |  |
| activated_count | flags.2?int | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| winner | 0 | Controlled by `flags`; present when this bit is set. |
| refunded | 1 | Controlled by `flags`; present when this bit is set. |
| gift_code_slug | 3 | Controlled by `flags`; present when this bit is set. |
| stars_prize | 4 | Controlled by `flags`; present when this bit is set. |
| activated_count | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsGiveawayInfoResults
```

Public access: `miniproto.raw.types.PaymentsGiveawayInfoResults`.

## Result family

[`payments.GiveawayInfo`](/reference/telegram/types/results/payments-giveaway-info/)

## Relationships

- Result family: [`payments.GiveawayInfo`](/reference/telegram/types/results/payments-giveaway-info/)
- Related constructors: [`payments.giveawayInfo`](/reference/telegram/types/payments/giveaway-info/)
- Returned by: [`payments.getGiveawayInfo()`](/reference/telegram/functions/payments/get-giveaway-info/)

[Schema sources](/reference/telegram/#provenance)
