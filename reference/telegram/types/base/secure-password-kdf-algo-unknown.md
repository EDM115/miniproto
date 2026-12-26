# securePasswordKdfAlgoUnknown

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/secure-password-kdf-algo-unknown/

## Signature

```tl
securePasswordKdfAlgoUnknown#004a8537 = SecurePasswordKdfAlgo;
```

## Result type

`SecurePasswordKdfAlgo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import SecurePasswordKdfAlgoUnknown
```

Public access: `miniproto.raw.types.SecurePasswordKdfAlgoUnknown`.

## Result family

[`SecurePasswordKdfAlgo`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-password-kdf-algo.md)

## Relationships

- Result family: [`SecurePasswordKdfAlgo`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-password-kdf-algo.md)
- Related constructors: [`securePasswordKdfAlgoPBKDF2HMACSHA512iter100000`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-password-kdf-algo-pbkdf2-hmacsha512iter100000.md), [`securePasswordKdfAlgoSHA512`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-password-kdf-algo-sha512.md)
- Accepted by: [`account.password`](https://edm115.github.io/miniproto/reference/telegram/types/account/password.md), [`secureSecretSettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-secret-settings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
