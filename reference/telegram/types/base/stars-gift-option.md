# starsGiftOption

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/stars-gift-option/

## Signature

```tl
starsGiftOption#5e0589f1 flags:# extended:flags.1?true stars:long store_product:flags.0?string currency:string amount:long = StarsGiftOption;
```

## Result type

`StarsGiftOption`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| extended | flags.1?true | flags.1 | — |  |
| stars | long | — | — |  |
| store_product | flags.0?string | flags.0 | — |  |
| currency | string | — | — |  |
| amount | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| extended | 1 | Controlled by `flags`; present when this bit is set. |
| store_product | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarsGiftOption
```

Public access: `miniproto.raw.types.StarsGiftOption`.

## Result family

[`StarsGiftOption`](https://edm115.github.io/miniproto/reference/telegram/types/results/stars-gift-option.md)

## Relationships

- Result family: [`StarsGiftOption`](https://edm115.github.io/miniproto/reference/telegram/types/results/stars-gift-option.md)
- Returned by: [`payments.getStarsGiftOptions()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-gift-options.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
