# securePasswordKdfAlgoPBKDF2HMACSHA512iter100000

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/secure-password-kdf-algo-pbkdf2-hmacsha512iter100000/

## Signature

```tl
securePasswordKdfAlgoPBKDF2HMACSHA512iter100000#bbf2dda0 salt:bytes = SecurePasswordKdfAlgo;
```

## Result type

`SecurePasswordKdfAlgo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| salt | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import SecurePasswordKdfAlgoPBKDF2HMACSHA512iter100000
```

Public access: `miniproto.raw.types.SecurePasswordKdfAlgoPBKDF2HMACSHA512iter100000`.

## Result family

[`SecurePasswordKdfAlgo`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-password-kdf-algo.md)

## Relationships

- Result family: [`SecurePasswordKdfAlgo`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-password-kdf-algo.md)
- Related constructors: [`securePasswordKdfAlgoSHA512`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-password-kdf-algo-sha512.md), [`securePasswordKdfAlgoUnknown`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-password-kdf-algo-unknown.md)
- Accepted by: [`account.password`](https://edm115.github.io/miniproto/reference/telegram/types/account/password.md), [`secureSecretSettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-secret-settings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
