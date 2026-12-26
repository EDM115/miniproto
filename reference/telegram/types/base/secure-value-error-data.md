# secureValueErrorData

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-error-data/

## Signature

```tl
secureValueErrorData#e8a40bd9 type:SecureValueType data_hash:bytes field:string text:string = SecureValueError;
```

## Result type

`SecureValueError`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| type | SecureValueType | — | — |  |
| data_hash | bytes | — | — |  |
| field | string | — | — |  |
| text | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import SecureValueErrorData
```

Public access: `miniproto.raw.types.SecureValueErrorData`.

## Result family

[`SecureValueError`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-value-error.md)

## Relationships

- Result family: [`SecureValueError`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-value-error.md)
- Related constructors: [`secureValueError`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-error.md), [`secureValueErrorFile`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-error-file.md), [`secureValueErrorFiles`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-error-files.md), [`secureValueErrorFrontSide`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-error-front-side.md), [`secureValueErrorReverseSide`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-error-reverse-side.md), [`secureValueErrorSelfie`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-error-selfie.md), [`secureValueErrorTranslationFile`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-error-translation-file.md), [`secureValueErrorTranslationFiles`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-error-translation-files.md)
- Accepted by: [`users.setSecureValueErrors()`](https://edm115.github.io/miniproto/reference/telegram/functions/users/set-secure-value-errors.md), [`account.authorizationForm`](https://edm115.github.io/miniproto/reference/telegram/types/account/authorization-form.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
