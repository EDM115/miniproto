# upload.reuploadCdnFile()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/upload/reupload-cdn-file/

## Signature

```tl
upload.reuploadCdnFile#9b2754a8 file_token:bytes request_token:bytes = Vector<FileHash>;
```

## Result type

`Vector<FileHash>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| file_token | bytes | — | — |  |
| request_token | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.functions import UploadReuploadCdnFile
```

Public access: `miniproto.raw.functions.UploadReuploadCdnFile`.

## Result family

[`FileHash`](https://edm115.github.io/miniproto/reference/telegram/types/results/file-hash.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CDN_METHOD_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/cdn-method-invalid.md) | You can't call this method in a CDN DC. |
| 400 | [`FILE_TOKEN_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/file-token-invalid.md) | The master DC did not accept the `file_token` (e.g., the token has expired). Continue downloading the file from the master DC using upload.getFile. |
| 400 | [`LOCATION_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/location-invalid.md) | The provided location is invalid. |
| 400 | [`REQUEST_TOKEN_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/request-token-invalid.md) | The master DC did not accept the `request_token` from the CDN DC. Continue downloading the file from the master DC using upload.getFile. |
| 400 | [`RSA_DECRYPT_FAILED`](https://edm115.github.io/miniproto/reference/telegram/errors/rsa-decrypt-failed.md) | Internal RSA decryption failed. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 500 | [`CDN_UPLOAD_TIMEOUT`](https://edm115.github.io/miniproto/reference/telegram/errors/cdn-upload-timeout.md) | A server-side timeout occurred while reuploading the file to the CDN DC. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`FileHash`](https://edm115.github.io/miniproto/reference/telegram/types/results/file-hash.md)
Known selected constructors: [`fileHash`](https://edm115.github.io/miniproto/reference/telegram/types/base/file-hash.md)

## Related methods

[`upload.getCdnFileHashes()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-cdn-file-hashes.md), [`upload.getFileHashes()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-file-hashes.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
