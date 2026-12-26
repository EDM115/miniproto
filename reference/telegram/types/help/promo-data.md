# help.promoData

Source: https://edm115.github.io/miniproto/reference/telegram/types/help/promo-data/

## Signature

```tl
help.promoData#08a4d87a flags:# proxy:flags.0?true expires:int peer:flags.3?Peer psa_type:flags.1?string psa_message:flags.2?string pending_suggestions:Vector<string> dismissed_suggestions:Vector<string> custom_pending_suggestion:flags.4?PendingSuggestion chats:Vector<Chat> users:Vector<User> = help.PromoData;
```

## Result type

`help.PromoData`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| proxy | flags.0?true | flags.0 | — |  |
| expires | int | — | — |  |
| peer | flags.3?Peer | flags.3 | — |  |
| psa_type | flags.1?string | flags.1 | — |  |
| psa_message | flags.2?string | flags.2 | — |  |
| pending_suggestions | Vector<string> | — | — |  |
| dismissed_suggestions | Vector<string> | — | — |  |
| custom_pending_suggestion | flags.4?PendingSuggestion | flags.4 | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| proxy | 0 | Controlled by `flags`; present when this bit is set. |
| peer | 3 | Controlled by `flags`; present when this bit is set. |
| psa_type | 1 | Controlled by `flags`; present when this bit is set. |
| psa_message | 2 | Controlled by `flags`; present when this bit is set. |
| custom_pending_suggestion | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import HelpPromoData
```

Public access: `miniproto.raw.types.HelpPromoData`.

## Result family

[`help.PromoData`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-promo-data.md)

## Relationships

- Result family: [`help.PromoData`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-promo-data.md)
- Related constructors: [`help.promoDataEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/help/promo-data-empty.md)
- Returned by: [`help.getPromoData()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/get-promo-data.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
