# passwordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/password-kdf-algo-sha256-sha256-pbkdf2-hmacsha512iter100000-sha256-mod-pow/

## Signature

```tl
passwordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow#3a912d4a salt1:bytes salt2:bytes g:int p:bytes = PasswordKdfAlgo;
```

## Result type

`PasswordKdfAlgo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| salt1 | bytes | — | — |  |
| salt2 | bytes | — | — |  |
| g | int | — | — |  |
| p | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import PasswordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow
```

Public access: `miniproto.raw.types.PasswordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow`.

## Result family

[`PasswordKdfAlgo`](https://edm115.github.io/miniproto/reference/telegram/types/results/password-kdf-algo.md)

## Relationships

- Result family: [`PasswordKdfAlgo`](https://edm115.github.io/miniproto/reference/telegram/types/results/password-kdf-algo.md)
- Related constructors: [`passwordKdfAlgoUnknown`](https://edm115.github.io/miniproto/reference/telegram/types/base/password-kdf-algo-unknown.md)
- Accepted by: [`account.password`](https://edm115.github.io/miniproto/reference/telegram/types/account/password.md), [`account.passwordInputSettings`](https://edm115.github.io/miniproto/reference/telegram/types/account/password-input-settings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
