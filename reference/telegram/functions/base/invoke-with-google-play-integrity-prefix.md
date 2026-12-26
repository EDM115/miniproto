# invokeWithGooglePlayIntegrityPrefix()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-google-play-integrity-prefix/

## Signature

```tl
invokeWithGooglePlayIntegrityPrefix#1df92984 nonce:string token:string = Error;
```

## Result type

`Error`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| nonce | string | — | — |  |
| token | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import InvokeWithGooglePlayIntegrityPrefix
```

Public access: `miniproto.raw.functions.InvokeWithGooglePlayIntegrityPrefix`.

## Result family

[`Error`](https://edm115.github.io/miniproto/reference/telegram/types/results/error.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`Error`](https://edm115.github.io/miniproto/reference/telegram/types/results/error.md)
Known selected constructors: [`error`](https://edm115.github.io/miniproto/reference/telegram/types/base/error.md)

## Related methods

[`invokeWithApnsSecretPrefix()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-apns-secret-prefix.md), [`invokeWithBusinessConnectionPrefix()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-business-connection-prefix.md), [`invokeWithReCaptchaPrefix()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-re-captcha-prefix.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
