# fragment.collectibleInfo

Source: https://edm115.github.io/miniproto/reference/telegram/types/fragment/collectible-info/

## Signature

```tl
fragment.collectibleInfo#6ebdff91 purchase_date:int currency:string amount:long crypto_currency:string crypto_amount:long url:string = fragment.CollectibleInfo;
```

## Result type

`fragment.CollectibleInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| purchase_date | int | — | — |  |
| currency | string | — | — |  |
| amount | long | — | — |  |
| crypto_currency | string | — | — |  |
| crypto_amount | long | — | — |  |
| url | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import FragmentCollectibleInfo
```

Public access: `miniproto.raw.types.FragmentCollectibleInfo`.

## Result family

[`fragment.CollectibleInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/fragment-collectible-info.md)

## Relationships

- Result family: [`fragment.CollectibleInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/fragment-collectible-info.md)
- Returned by: [`fragment.getCollectibleInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/fragment/get-collectible-info.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
