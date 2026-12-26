# error

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/error/

## Signature

```tl
error#c4b9f9bb code:int text:string = Error;
```

## Result type

`Error`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| code | int | — | — |  |
| text | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import Error
```

Public access: `miniproto.raw.types.Error`.

## Result family

[`Error`](https://edm115.github.io/miniproto/reference/telegram/types/results/error.md)

## Relationships

- Result family: [`Error`](https://edm115.github.io/miniproto/reference/telegram/types/results/error.md)
- Returned by: [`invokeWithApnsSecretPrefix()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-apns-secret-prefix.md), [`invokeWithBusinessConnectionPrefix()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-business-connection-prefix.md), [`invokeWithGooglePlayIntegrityPrefix()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-google-play-integrity-prefix.md), [`invokeWithReCaptchaPrefix()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-re-captcha-prefix.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
