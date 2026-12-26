# cdnPublicKey

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/cdn-public-key/

## Signature

```tl
cdnPublicKey#c982eaba dc_id:int public_key:string = CdnPublicKey;
```

## Result type

`CdnPublicKey`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| dc_id | int | — | — |  |
| public_key | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import CdnPublicKey
```

Public access: `miniproto.raw.types.CdnPublicKey`.

## Result family

[`CdnPublicKey`](https://edm115.github.io/miniproto/reference/telegram/types/results/cdn-public-key.md)

## Relationships

- Result family: [`CdnPublicKey`](https://edm115.github.io/miniproto/reference/telegram/types/results/cdn-public-key.md)
- Accepted by: [`cdnConfig`](https://edm115.github.io/miniproto/reference/telegram/types/base/cdn-config.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
