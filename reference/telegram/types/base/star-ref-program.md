# starRefProgram

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/star-ref-program/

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

[`StarRefProgram`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-ref-program.md)

## Relationships

- Result family: [`StarRefProgram`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-ref-program.md)
- Accepted by: [`payments.suggestedStarRefBots`](https://edm115.github.io/miniproto/reference/telegram/types/payments/suggested-star-ref-bots.md), [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md)
- Returned by: [`bots.updateStarRefProgram()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/update-star-ref-program.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
