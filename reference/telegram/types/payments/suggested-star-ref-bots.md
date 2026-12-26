# payments.suggestedStarRefBots

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/suggested-star-ref-bots/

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

[`payments.SuggestedStarRefBots`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-suggested-star-ref-bots.md)

## Relationships

- Result family: [`payments.SuggestedStarRefBots`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-suggested-star-ref-bots.md)
- Returned by: [`payments.getSuggestedStarRefBots()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-suggested-star-ref-bots.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
