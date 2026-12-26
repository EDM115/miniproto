---
title: "inputStickerSetThumbLegacy"
description: "Telegram type inputStickerSetThumbLegacy returning InputFileLocation."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputStickerSetThumbLegacy"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0dbaeae9"
---

## Signature

```tl
inputStickerSetThumbLegacy#0dbaeae9 stickerset:InputStickerSet volume_id:long local_id:int = InputFileLocation;
```

## Result type

`InputFileLocation`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| stickerset | InputStickerSet | — | — |  |
| volume_id | long | — | — |  |
| local_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputStickerSetThumbLegacy
```

Public access: `miniproto.raw.types.InputStickerSetThumbLegacy`.

## Result family

[`InputFileLocation`](/reference/telegram/types/results/input-file-location/)

## Relationships

- Result family: [`InputFileLocation`](/reference/telegram/types/results/input-file-location/)
- Related constructors: [`inputDocumentFileLocation`](/reference/telegram/types/base/input-document-file-location/), [`inputEncryptedFileLocation`](/reference/telegram/types/base/input-encrypted-file-location/), [`inputFileLocation`](/reference/telegram/types/base/input-file-location/), [`inputGroupCallStream`](/reference/telegram/types/base/input-group-call-stream/), [`inputPeerPhotoFileLocation`](/reference/telegram/types/base/input-peer-photo-file-location/), [`inputPeerPhotoFileLocationLegacy`](/reference/telegram/types/base/input-peer-photo-file-location-legacy/), [`inputPhotoFileLocation`](/reference/telegram/types/base/input-photo-file-location/), [`inputPhotoLegacyFileLocation`](/reference/telegram/types/base/input-photo-legacy-file-location/), [`inputSecureFileLocation`](/reference/telegram/types/base/input-secure-file-location/), [`inputStickerSetThumb`](/reference/telegram/types/base/input-sticker-set-thumb/), [`inputTakeoutFileLocation`](/reference/telegram/types/base/input-takeout-file-location/)
- Accepted by: [`upload.getFile()`](/reference/telegram/functions/upload/get-file/), [`upload.getFileHashes()`](/reference/telegram/functions/upload/get-file-hashes/)

[Schema sources](/reference/telegram/#provenance)
