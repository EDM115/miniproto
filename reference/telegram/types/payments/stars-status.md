# payments.starsStatus

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/stars-status/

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

[`payments.StarsStatus`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-stars-status.md)

## Relationships

- Result family: [`payments.StarsStatus`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-stars-status.md)
- Returned by: [`payments.getStarsStatus()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-status.md), [`payments.getStarsSubscriptions()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-subscriptions.md), [`payments.getStarsTransactions()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-transactions.md), [`payments.getStarsTransactionsByID()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-transactions-by-id.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
