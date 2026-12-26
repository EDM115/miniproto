---
title: "inputPeerPhotoFileLocationLegacy"
description: "Telegram type inputPeerPhotoFileLocationLegacy returning InputFileLocation."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputPeerPhotoFileLocationLegacy"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x27d69997"
---

## Signature

```tl
inputPeerPhotoFileLocationLegacy#27d69997 flags:# big:flags.0?true peer:InputPeer volume_id:long local_id:int = InputFileLocation;
```

## Result type

`InputFileLocation`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| big | flags.0?true | flags.0 | — |  |
| peer | InputPeer | — | — |  |
| volume_id | long | — | — |  |
| local_id | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| big | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputPeerPhotoFileLocationLegacy
```

Public access: `miniproto.raw.types.InputPeerPhotoFileLocationLegacy`.

## Result family

[`InputFileLocation`](/reference/telegram/types/results/input-file-location/)

## Relationships

- Result family: [`InputFileLocation`](/reference/telegram/types/results/input-file-location/)
- Related constructors: [`inputDocumentFileLocation`](/reference/telegram/types/base/input-document-file-location/), [`inputEncryptedFileLocation`](/reference/telegram/types/base/input-encrypted-file-location/), [`inputFileLocation`](/reference/telegram/types/base/input-file-location/), [`inputGroupCallStream`](/reference/telegram/types/base/input-group-call-stream/), [`inputPeerPhotoFileLocation`](/reference/telegram/types/base/input-peer-photo-file-location/), [`inputPhotoFileLocation`](/reference/telegram/types/base/input-photo-file-location/), [`inputPhotoLegacyFileLocation`](/reference/telegram/types/base/input-photo-legacy-file-location/), [`inputSecureFileLocation`](/reference/telegram/types/base/input-secure-file-location/), [`inputStickerSetThumb`](/reference/telegram/types/base/input-sticker-set-thumb/), [`inputStickerSetThumbLegacy`](/reference/telegram/types/base/input-sticker-set-thumb-legacy/), [`inputTakeoutFileLocation`](/reference/telegram/types/base/input-takeout-file-location/)
- Accepted by: [`upload.getFile()`](/reference/telegram/functions/upload/get-file/), [`upload.getFileHashes()`](/reference/telegram/functions/upload/get-file-hashes/)

[Schema sources](/reference/telegram/#provenance)
