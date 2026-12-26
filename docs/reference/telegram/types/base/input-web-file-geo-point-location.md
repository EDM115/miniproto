---
title: "inputWebFileGeoPointLocation"
description: "Telegram type inputWebFileGeoPointLocation returning InputWebFileLocation."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputWebFileGeoPointLocation"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9f2221c9"
---

## Signature

```tl
inputWebFileGeoPointLocation#9f2221c9 geo_point:InputGeoPoint access_hash:long w:int h:int zoom:int scale:int = InputWebFileLocation;
```

## Result type

`InputWebFileLocation`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| geo_point | InputGeoPoint | — | — |  |
| access_hash | long | — | — |  |
| w | int | — | — |  |
| h | int | — | — |  |
| zoom | int | — | — |  |
| scale | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputWebFileGeoPointLocation
```

Public access: `miniproto.raw.types.InputWebFileGeoPointLocation`.

## Result family

[`InputWebFileLocation`](/reference/telegram/types/results/input-web-file-location/)

## Relationships

- Result family: [`InputWebFileLocation`](/reference/telegram/types/results/input-web-file-location/)
- Related constructors: [`inputWebFileAudioAlbumThumbLocation`](/reference/telegram/types/base/input-web-file-audio-album-thumb-location/), [`inputWebFileLocation`](/reference/telegram/types/base/input-web-file-location/)
- Accepted by: [`upload.getWebFile()`](/reference/telegram/functions/upload/get-web-file/)

[Schema sources](/reference/telegram/#provenance)
