# secureValueHash

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-hash/

## Signature

```tl
secureValueHash#ed1ecdb0 type:SecureValueType hash:bytes = SecureValueHash;
```

## Result type

`SecureValueHash`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| type | SecureValueType | — | — |  |
| hash | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import SecureValueHash
```

Public access: `miniproto.raw.types.SecureValueHash`.

## Result family

[`SecureValueHash`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-value-hash.md)

## Relationships

- Result family: [`SecureValueHash`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-value-hash.md)
- Accepted by: [`account.acceptAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/accept-authorization.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
