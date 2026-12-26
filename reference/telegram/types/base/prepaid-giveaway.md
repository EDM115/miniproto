# prepaidGiveaway

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/prepaid-giveaway/

## Signature

```tl
prepaidGiveaway#b2539d54 id:long months:int quantity:int date:int = PrepaidGiveaway;
```

## Result type

`PrepaidGiveaway`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| months | int | — | — |  |
| quantity | int | — | — |  |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import PrepaidGiveaway
```

Public access: `miniproto.raw.types.PrepaidGiveaway`.

## Result family

[`PrepaidGiveaway`](https://edm115.github.io/miniproto/reference/telegram/types/results/prepaid-giveaway.md)

## Relationships

- Result family: [`PrepaidGiveaway`](https://edm115.github.io/miniproto/reference/telegram/types/results/prepaid-giveaway.md)
- Related constructors: [`prepaidStarsGiveaway`](https://edm115.github.io/miniproto/reference/telegram/types/base/prepaid-stars-giveaway.md)
- Accepted by: [`premium.boostsStatus`](https://edm115.github.io/miniproto/reference/telegram/types/premium/boosts-status.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
