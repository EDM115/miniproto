# secureValueErrorTranslationFiles

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-error-translation-files/

## Signature

```tl
secureValueErrorTranslationFiles#34636dd8 type:SecureValueType file_hash:Vector<bytes> text:string = SecureValueError;
```

## Result type

`SecureValueError`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| type | SecureValueType | — | — |  |
| file_hash | Vector<bytes> | — | — |  |
| text | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import SecureValueErrorTranslationFiles
```

Public access: `miniproto.raw.types.SecureValueErrorTranslationFiles`.

## Result family

[`SecureValueError`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-value-error.md)

## Relationships

- Result family: [`SecureValueError`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-value-error.md)
- Related constructors: [`secureValueError`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-error.md), [`secureValueErrorData`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-error-data.md), [`secureValueErrorFile`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-error-file.md), [`secureValueErrorFiles`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-error-files.md), [`secureValueErrorFrontSide`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-error-front-side.md), [`secureValueErrorReverseSide`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-error-reverse-side.md), [`secureValueErrorSelfie`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-error-selfie.md), [`secureValueErrorTranslationFile`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-error-translation-file.md)
- Accepted by: [`users.setSecureValueErrors()`](https://edm115.github.io/miniproto/reference/telegram/functions/users/set-secure-value-errors.md), [`account.authorizationForm`](https://edm115.github.io/miniproto/reference/telegram/types/account/authorization-form.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
