# payments.giveawayInfoResults

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/giveaway-info-results/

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

[`payments.GiveawayInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-giveaway-info.md)

## Relationships

- Result family: [`payments.GiveawayInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-giveaway-info.md)
- Related constructors: [`payments.giveawayInfo`](https://edm115.github.io/miniproto/reference/telegram/types/payments/giveaway-info.md)
- Returned by: [`payments.getGiveawayInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-giveaway-info.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
