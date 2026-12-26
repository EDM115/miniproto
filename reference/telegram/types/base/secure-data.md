# secureData

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/secure-data/

## Signature

```tl
secureData#8aeabec3 data:bytes data_hash:bytes secret:bytes = SecureData;
```

## Result type

`SecureData`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| data | bytes | — | — |  |
| data_hash | bytes | — | — |  |
| secret | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import SecureData
```

Public access: `miniproto.raw.types.SecureData`.

## Result family

[`SecureData`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-data.md)

## Relationships

- Result family: [`SecureData`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-data.md)
- Accepted by: [`inputSecureValue`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-secure-value.md), [`secureValue`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
