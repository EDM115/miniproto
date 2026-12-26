---
title: "payments.starsStatus"
description: "Telegram type payments.starsStatus returning payments.StarsStatus."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starsStatus"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x6c9ce8ed"
---

## Signature

```tl
payments.starsStatus#6c9ce8ed flags:# balance:StarsAmount subscriptions:flags.1?Vector<StarsSubscription> subscriptions_next_offset:flags.2?string subscriptions_missing_balance:flags.4?long history:flags.3?Vector<StarsTransaction> next_offset:flags.0?string chats:Vector<Chat> users:Vector<User> = payments.StarsStatus;
```

## Result type

`payments.StarsStatus`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| balance | StarsAmount | — | — |  |
| subscriptions | flags.1?Vector<StarsSubscription> | flags.1 | — |  |
| subscriptions_next_offset | flags.2?string | flags.2 | — |  |
| subscriptions_missing_balance | flags.4?long | flags.4 | — |  |
| history | flags.3?Vector<StarsTransaction> | flags.3 | — |  |
| next_offset | flags.0?string | flags.0 | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| subscriptions | 1 | Controlled by `flags`; present when this bit is set. |
| subscriptions_next_offset | 2 | Controlled by `flags`; present when this bit is set. |
| subscriptions_missing_balance | 4 | Controlled by `flags`; present when this bit is set. |
| history | 3 | Controlled by `flags`; present when this bit is set. |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsStarsStatus
```

Public access: `miniproto.raw.types.PaymentsStarsStatus`.

## Result family

[`payments.StarsStatus`](/reference/telegram/types/results/payments-stars-status/)

## Relationships

- Result family: [`payments.StarsStatus`](/reference/telegram/types/results/payments-stars-status/)
- Returned by: [`payments.getStarsStatus()`](/reference/telegram/functions/payments/get-stars-status/), [`payments.getStarsSubscriptions()`](/reference/telegram/functions/payments/get-stars-subscriptions/), [`payments.getStarsTransactions()`](/reference/telegram/functions/payments/get-stars-transactions/), [`payments.getStarsTransactionsByID()`](/reference/telegram/functions/payments/get-stars-transactions-by-id/)

[Schema sources](/reference/telegram/#provenance)
