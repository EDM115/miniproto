# premiumGiftCodeOption

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/premium-gift-code-option/

## Signature

```tl
premiumGiftCodeOption#257e962b flags:# users:int months:int store_product:flags.0?string store_quantity:flags.1?int currency:string amount:long = PremiumGiftCodeOption;
```

## Result type

`PremiumGiftCodeOption`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| users | int | — | — |  |
| months | int | — | — |  |
| store_product | flags.0?string | flags.0 | — |  |
| store_quantity | flags.1?int | flags.1 | — |  |
| currency | string | — | — |  |
| amount | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| store_product | 0 | Controlled by `flags`; present when this bit is set. |
| store_quantity | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PremiumGiftCodeOption
```

Public access: `miniproto.raw.types.PremiumGiftCodeOption`.

## Result family

[`PremiumGiftCodeOption`](https://edm115.github.io/miniproto/reference/telegram/types/results/premium-gift-code-option.md)

## Relationships

- Result family: [`PremiumGiftCodeOption`](https://edm115.github.io/miniproto/reference/telegram/types/results/premium-gift-code-option.md)
- Accepted by: [`inputInvoicePremiumGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-gift-code.md)
- Returned by: [`payments.getPremiumGiftCodeOptions()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-premium-gift-code-options.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
