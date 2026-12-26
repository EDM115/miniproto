---
title: "inputDocumentFileLocation"
description: "Telegram type inputDocumentFileLocation returning InputFileLocation."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputDocumentFileLocation"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xbad07584"
---

## Signature

```tl
inputDocumentFileLocation#bad07584 id:long access_hash:long file_reference:bytes thumb_size:string = InputFileLocation;
```

## Result type

`InputFileLocation`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| file_reference | bytes | — | — |  |
| thumb_size | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputDocumentFileLocation
```

Public access: `miniproto.raw.types.InputDocumentFileLocation`.

## Result family

[`InputFileLocation`](/reference/telegram/types/results/input-file-location/)

## Relationships

- Result family: [`InputFileLocation`](/reference/telegram/types/results/input-file-location/)
- Related constructors: [`inputEncryptedFileLocation`](/reference/telegram/types/base/input-encrypted-file-location/), [`inputFileLocation`](/reference/telegram/types/base/input-file-location/), [`inputGroupCallStream`](/reference/telegram/types/base/input-group-call-stream/), [`inputPeerPhotoFileLocation`](/reference/telegram/types/base/input-peer-photo-file-location/), [`inputPeerPhotoFileLocationLegacy`](/reference/telegram/types/base/input-peer-photo-file-location-legacy/), [`inputPhotoFileLocation`](/reference/telegram/types/base/input-photo-file-location/), [`inputPhotoLegacyFileLocation`](/reference/telegram/types/base/input-photo-legacy-file-location/), [`inputSecureFileLocation`](/reference/telegram/types/base/input-secure-file-location/), [`inputStickerSetThumb`](/reference/telegram/types/base/input-sticker-set-thumb/), [`inputStickerSetThumbLegacy`](/reference/telegram/types/base/input-sticker-set-thumb-legacy/), [`inputTakeoutFileLocation`](/reference/telegram/types/base/input-takeout-file-location/)
- Accepted by: [`upload.getFile()`](/reference/telegram/functions/upload/get-file/), [`upload.getFileHashes()`](/reference/telegram/functions/upload/get-file-hashes/)

[Schema sources](/reference/telegram/#provenance)
