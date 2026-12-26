---
title: "upload.getWebFile"
description: "Telegram function upload.getWebFile() returning upload.WebFile."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "upload.getWebFile"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "upload"
layer: 238
schema_source: "tdlib"
constructor_id: "0x24e6818d"
---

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

[`upload.WebFile`](/reference/telegram/types/results/upload-web-file/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`DOCUMENT_INVALID`](/reference/telegram/errors/document-invalid/) | The specified document is invalid. |
| 400 | [`LOCATION_INVALID`](/reference/telegram/errors/location-invalid/) | The provided location is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputWebFileLocation`](/reference/telegram/types/results/input-web-file-location/)
Known selected constructors: [`inputWebFileAudioAlbumThumbLocation`](/reference/telegram/types/base/input-web-file-audio-album-thumb-location/), [`inputWebFileGeoPointLocation`](/reference/telegram/types/base/input-web-file-geo-point-location/), [`inputWebFileLocation`](/reference/telegram/types/base/input-web-file-location/)

## Returned types

[`upload.WebFile`](/reference/telegram/types/results/upload-web-file/)
Known selected constructors: [`upload.webFile`](/reference/telegram/types/upload/web-file/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
