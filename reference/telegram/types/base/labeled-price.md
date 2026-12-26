# labeledPrice

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/labeled-price/

## Signature

```tl
labeledPrice#cb296bf8 label:string amount:long = LabeledPrice;
```

## Result type

`LabeledPrice`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| label | string | — | — |  |
| amount | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import LabeledPrice
```

Public access: `miniproto.raw.types.LabeledPrice`.

## Result family

[`LabeledPrice`](https://edm115.github.io/miniproto/reference/telegram/types/results/labeled-price.md)

## Relationships

- Result family: [`LabeledPrice`](https://edm115.github.io/miniproto/reference/telegram/types/results/labeled-price.md)
- Accepted by: [`invoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/invoice.md), [`shippingOption`](https://edm115.github.io/miniproto/reference/telegram/types/base/shipping-option.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
