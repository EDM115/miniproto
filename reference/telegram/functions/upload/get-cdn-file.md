# upload.getCdnFile()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-cdn-file/

## Signature

```tl
upload.getCdnFile#395f69da file_token:bytes offset:long limit:int = upload.CdnFile;
```

## Result type

`upload.CdnFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| file_token | bytes | — | — |  |
| offset | long | — | — |  |
| limit | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import UploadGetCdnFile
```

Public access: `miniproto.raw.functions.UploadGetCdnFile`.

## Result family

[`upload.CdnFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/upload-cdn-file.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`FILE_TOKEN_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/file-token-invalid.md) | The master DC did not accept the `file_token` (e.g., the token has expired). Continue downloading the file from the master DC using upload.getFile. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 404 | [`METHOD_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/method-invalid-404.md) | The specified method is invalid. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`upload.CdnFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/upload-cdn-file.md)
Known selected constructors: [`upload.cdnFile`](https://edm115.github.io/miniproto/reference/telegram/types/upload/cdn-file.md), [`upload.cdnFileReuploadNeeded`](https://edm115.github.io/miniproto/reference/telegram/types/upload/cdn-file-reupload-needed.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
