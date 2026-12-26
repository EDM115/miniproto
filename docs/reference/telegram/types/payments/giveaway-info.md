---
title: "payments.giveawayInfo"
description: "Telegram type payments.giveawayInfo returning payments.GiveawayInfo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.giveawayInfo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4367daa0"
---

## Signature

```tl
payments.giveawayInfo#4367daa0 flags:# participating:flags.0?true preparing_results:flags.3?true start_date:int joined_too_early_date:flags.1?int admin_disallowed_chat_id:flags.2?long disallowed_country:flags.4?string = payments.GiveawayInfo;
```

## Result type

`payments.GiveawayInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| participating | flags.0?true | flags.0 | — |  |
| preparing_results | flags.3?true | flags.3 | — |  |
| start_date | int | — | — |  |
| joined_too_early_date | flags.1?int | flags.1 | — |  |
| admin_disallowed_chat_id | flags.2?long | flags.2 | — |  |
| disallowed_country | flags.4?string | flags.4 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| participating | 0 | Controlled by `flags`; present when this bit is set. |
| preparing_results | 3 | Controlled by `flags`; present when this bit is set. |
| joined_too_early_date | 1 | Controlled by `flags`; present when this bit is set. |
| admin_disallowed_chat_id | 2 | Controlled by `flags`; present when this bit is set. |
| disallowed_country | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsGiveawayInfo
```

Public access: `miniproto.raw.types.PaymentsGiveawayInfo`.

## Result family

[`payments.GiveawayInfo`](/reference/telegram/types/results/payments-giveaway-info/)

## Relationships

- Result family: [`payments.GiveawayInfo`](/reference/telegram/types/results/payments-giveaway-info/)
- Related constructors: [`payments.giveawayInfoResults`](/reference/telegram/types/payments/giveaway-info-results/)
- Returned by: [`payments.getGiveawayInfo()`](/reference/telegram/functions/payments/get-giveaway-info/)

[Schema sources](/reference/telegram/#provenance)
