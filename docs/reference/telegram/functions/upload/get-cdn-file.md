---
title: "upload.getCdnFile"
description: "Telegram function upload.getCdnFile() returning upload.CdnFile."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "upload.getCdnFile"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "upload"
layer: 238
schema_source: "tdlib"
constructor_id: "0x395f69da"
---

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

[`upload.CdnFile`](/reference/telegram/types/results/upload-cdn-file/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`FILE_TOKEN_INVALID`](/reference/telegram/errors/file-token-invalid/) | The master DC did not accept the `file_token` (e.g., the token has expired). Continue downloading the file from the master DC using upload.getFile. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 404 | [`METHOD_INVALID`](/reference/telegram/errors/method-invalid-404/) | The specified method is invalid. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`upload.CdnFile`](/reference/telegram/types/results/upload-cdn-file/)
Known selected constructors: [`upload.cdnFile`](/reference/telegram/types/upload/cdn-file/), [`upload.cdnFileReuploadNeeded`](/reference/telegram/types/upload/cdn-file-reupload-needed/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
