# secureSecretSettings

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/secure-secret-settings/

## Signature

```tl
secureSecretSettings#1527bcac secure_algo:SecurePasswordKdfAlgo secure_secret:bytes secure_secret_id:long = SecureSecretSettings;
```

## Result type

`SecureSecretSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| secure_algo | SecurePasswordKdfAlgo | — | — |  |
| secure_secret | bytes | — | — |  |
| secure_secret_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import SecureSecretSettings
```

Public access: `miniproto.raw.types.SecureSecretSettings`.

## Result family

[`SecureSecretSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-secret-settings.md)

## Relationships

- Result family: [`SecureSecretSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-secret-settings.md)
- Accepted by: [`account.passwordInputSettings`](https://edm115.github.io/miniproto/reference/telegram/types/account/password-input-settings.md), [`account.passwordSettings`](https://edm115.github.io/miniproto/reference/telegram/types/account/password-settings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
