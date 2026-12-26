# postAddress

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/post-address/

## Signature

```tl
postAddress#1e8caaeb street_line1:string street_line2:string city:string state:string country_iso2:string post_code:string = PostAddress;
```

## Result type

`PostAddress`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| street_line1 | string | — | — |  |
| street_line2 | string | — | — |  |
| city | string | — | — |  |
| state | string | — | — |  |
| country_iso2 | string | — | — |  |
| post_code | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import PostAddress
```

Public access: `miniproto.raw.types.PostAddress`.

## Result family

[`PostAddress`](https://edm115.github.io/miniproto/reference/telegram/types/results/post-address.md)

## Relationships

- Result family: [`PostAddress`](https://edm115.github.io/miniproto/reference/telegram/types/results/post-address.md)
- Accepted by: [`paymentRequestedInfo`](https://edm115.github.io/miniproto/reference/telegram/types/base/payment-requested-info.md), [`updateBotShippingQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-shipping-query.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
