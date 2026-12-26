# upload.getWebFile()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-web-file/

## Signature

```tl
upload.getWebFile#24e6818d location:InputWebFileLocation offset:int limit:int = upload.WebFile;
```

## Result type

`upload.WebFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| location | InputWebFileLocation | — | — |  |
| offset | int | — | — |  |
| limit | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import UploadGetWebFile
```

Public access: `miniproto.raw.functions.UploadGetWebFile`.

## Result family

[`upload.WebFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/upload-web-file.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`DOCUMENT_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/document-invalid.md) | The specified document is invalid. |
| 400 | [`LOCATION_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/location-invalid.md) | The provided location is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputWebFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-web-file-location.md)
Known selected constructors: [`inputWebFileAudioAlbumThumbLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-file-audio-album-thumb-location.md), [`inputWebFileGeoPointLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-file-geo-point-location.md), [`inputWebFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-file-location.md)

## Returned types

[`upload.WebFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/upload-web-file.md)
Known selected constructors: [`upload.webFile`](https://edm115.github.io/miniproto/reference/telegram/types/upload/web-file.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
