# secureCredentialsEncrypted

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/secure-credentials-encrypted/

## Signature

```tl
secureCredentialsEncrypted#33f0ea47 data:bytes hash:bytes secret:bytes = SecureCredentialsEncrypted;
```

## Result type

`SecureCredentialsEncrypted`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| data | bytes | — | — |  |
| hash | bytes | — | — |  |
| secret | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import SecureCredentialsEncrypted
```

Public access: `miniproto.raw.types.SecureCredentialsEncrypted`.

## Result family

[`SecureCredentialsEncrypted`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-credentials-encrypted.md)

## Relationships

- Result family: [`SecureCredentialsEncrypted`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-credentials-encrypted.md)
- Accepted by: [`account.acceptAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/accept-authorization.md), [`messageActionSecureValuesSentMe`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-secure-values-sent-me.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
