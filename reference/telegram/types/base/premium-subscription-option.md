# premiumSubscriptionOption

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/premium-subscription-option/

## Signature

```tl
premiumSubscriptionOption#5f2d1df2 flags:# current:flags.1?true can_purchase_upgrade:flags.2?true transaction:flags.3?string months:int currency:string amount:long bot_url:string store_product:flags.0?string = PremiumSubscriptionOption;
```

## Result type

`PremiumSubscriptionOption`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| current | flags.1?true | flags.1 | — |  |
| can_purchase_upgrade | flags.2?true | flags.2 | — |  |
| transaction | flags.3?string | flags.3 | — |  |
| months | int | — | — |  |
| currency | string | — | — |  |
| amount | long | — | — |  |
| bot_url | string | — | — |  |
| store_product | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| current | 1 | Controlled by `flags`; present when this bit is set. |
| can_purchase_upgrade | 2 | Controlled by `flags`; present when this bit is set. |
| transaction | 3 | Controlled by `flags`; present when this bit is set. |
| store_product | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PremiumSubscriptionOption
```

Public access: `miniproto.raw.types.PremiumSubscriptionOption`.

## Result family

[`PremiumSubscriptionOption`](https://edm115.github.io/miniproto/reference/telegram/types/results/premium-subscription-option.md)

## Relationships

- Result family: [`PremiumSubscriptionOption`](https://edm115.github.io/miniproto/reference/telegram/types/results/premium-subscription-option.md)
- Accepted by: [`help.premiumPromo`](https://edm115.github.io/miniproto/reference/telegram/types/help/premium-promo.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
