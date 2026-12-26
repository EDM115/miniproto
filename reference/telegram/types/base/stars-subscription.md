# starsSubscription

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/stars-subscription/

## Signature

```tl
starsSubscription#2e6eab1a flags:# canceled:flags.0?true can_refulfill:flags.1?true missing_balance:flags.2?true bot_canceled:flags.7?true id:string peer:Peer until_date:int pricing:StarsSubscriptionPricing chat_invite_hash:flags.3?string title:flags.4?string photo:flags.5?WebDocument invoice_slug:flags.6?string = StarsSubscription;
```

## Result type

`StarsSubscription`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| canceled | flags.0?true | flags.0 | — |  |
| can_refulfill | flags.1?true | flags.1 | — |  |
| missing_balance | flags.2?true | flags.2 | — |  |
| bot_canceled | flags.7?true | flags.7 | — |  |
| id | string | — | — |  |
| peer | Peer | — | — |  |
| until_date | int | — | — |  |
| pricing | StarsSubscriptionPricing | — | — |  |
| chat_invite_hash | flags.3?string | flags.3 | — |  |
| title | flags.4?string | flags.4 | — |  |
| photo | flags.5?WebDocument | flags.5 | — |  |
| invoice_slug | flags.6?string | flags.6 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| canceled | 0 | Controlled by `flags`; present when this bit is set. |
| can_refulfill | 1 | Controlled by `flags`; present when this bit is set. |
| missing_balance | 2 | Controlled by `flags`; present when this bit is set. |
| bot_canceled | 7 | Controlled by `flags`; present when this bit is set. |
| chat_invite_hash | 3 | Controlled by `flags`; present when this bit is set. |
| title | 4 | Controlled by `flags`; present when this bit is set. |
| photo | 5 | Controlled by `flags`; present when this bit is set. |
| invoice_slug | 6 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarsSubscription
```

Public access: `miniproto.raw.types.StarsSubscription`.

## Result family

[`StarsSubscription`](https://edm115.github.io/miniproto/reference/telegram/types/results/stars-subscription.md)

## Relationships

- Result family: [`StarsSubscription`](https://edm115.github.io/miniproto/reference/telegram/types/results/stars-subscription.md)
- Accepted by: [`payments.starsStatus`](https://edm115.github.io/miniproto/reference/telegram/types/payments/stars-status.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
