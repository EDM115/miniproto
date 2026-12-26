# payments.getResaleStarGifts()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-resale-star-gifts/

## Signature

```tl
payments.getResaleStarGifts#7a5fa236 flags:# sort_by_price:flags.1?true sort_by_num:flags.2?true for_craft:flags.4?true stars_only:flags.5?true ton_only:flags.6?true fragment_only:flags.7?true attributes_hash:flags.0?long gift_id:long attributes:flags.3?Vector<StarGiftAttributeId> offset:string limit:int = payments.ResaleStarGifts;
```

## Result type

`payments.ResaleStarGifts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| sort_by_price | flags.1?true | flags.1 | — |  |
| sort_by_num | flags.2?true | flags.2 | — |  |
| for_craft | flags.4?true | flags.4 | — |  |
| stars_only | flags.5?true | flags.5 | — |  |
| ton_only | flags.6?true | flags.6 | — |  |
| fragment_only | flags.7?true | flags.7 | — |  |
| attributes_hash | flags.0?long | flags.0 | — |  |
| gift_id | long | — | — |  |
| attributes | flags.3?Vector<StarGiftAttributeId> | flags.3 | — |  |
| offset | string | — | — |  |
| limit | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| sort_by_price | 1 | Controlled by `flags`; present when this bit is set. |
| sort_by_num | 2 | Controlled by `flags`; present when this bit is set. |
| for_craft | 4 | Controlled by `flags`; present when this bit is set. |
| stars_only | 5 | Controlled by `flags`; present when this bit is set. |
| ton_only | 6 | Controlled by `flags`; present when this bit is set. |
| fragment_only | 7 | Controlled by `flags`; present when this bit is set. |
| attributes_hash | 0 | Controlled by `flags`; present when this bit is set. |
| attributes | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetResaleStarGifts
```

Public access: `miniproto.raw.functions.PaymentsGetResaleStarGifts`.

## Result family

[`payments.ResaleStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-resale-star-gifts.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`STARGIFT_ATTRIBUTE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-attribute-invalid.md) | One of the specified star gift attributes is invalid. |
| 400 | [`STARGIFT_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/stargift-invalid.md) | The passed gift is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`StarGiftAttributeId`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-gift-attribute-id.md)
Known selected constructors: [`starGiftAttributeIdBackdrop`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-id-backdrop.md), [`starGiftAttributeIdModel`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-id-model.md), [`starGiftAttributeIdPattern`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-id-pattern.md)

## Returned types

[`payments.ResaleStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-resale-star-gifts.md)
Known selected constructors: [`payments.resaleStarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/resale-star-gifts.md)

## Related methods

[`payments.getResaleStarGiftsMerged()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-resale-star-gifts-merged.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
