# starsTopupOption

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/stars-topup-option/

## Signature

```tl
starsTopupOption#0bd915c0 flags:# extended:flags.1?true stars:long store_product:flags.0?string currency:string amount:long = StarsTopupOption;
```

## Result type

`StarsTopupOption`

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
from miniproto.raw.types import StarsTopupOption
```

Public access: `miniproto.raw.types.StarsTopupOption`.

## Result family

[`StarsTopupOption`](https://edm115.github.io/miniproto/reference/telegram/types/results/stars-topup-option.md)

## Relationships

- Result family: [`StarsTopupOption`](https://edm115.github.io/miniproto/reference/telegram/types/results/stars-topup-option.md)
- Returned by: [`payments.getStarsTopupOptions()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-stars-topup-options.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
