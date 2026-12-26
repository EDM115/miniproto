# prepaidStarsGiveaway

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/prepaid-stars-giveaway/

## Signature

```tl
prepaidStarsGiveaway#9a9d77e0 id:long stars:long quantity:int boosts:int date:int = PrepaidGiveaway;
```

## Result type

`PrepaidGiveaway`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| stars | long | — | — |  |
| quantity | int | — | — |  |
| boosts | int | — | — |  |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import PrepaidStarsGiveaway
```

Public access: `miniproto.raw.types.PrepaidStarsGiveaway`.

## Result family

[`PrepaidGiveaway`](https://edm115.github.io/miniproto/reference/telegram/types/results/prepaid-giveaway.md)

## Relationships

- Result family: [`PrepaidGiveaway`](https://edm115.github.io/miniproto/reference/telegram/types/results/prepaid-giveaway.md)
- Related constructors: [`prepaidGiveaway`](https://edm115.github.io/miniproto/reference/telegram/types/base/prepaid-giveaway.md)
- Accepted by: [`premium.boostsStatus`](https://edm115.github.io/miniproto/reference/telegram/types/premium/boosts-status.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
