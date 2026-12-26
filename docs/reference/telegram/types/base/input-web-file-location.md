---
title: "inputWebFileLocation"
description: "Telegram type inputWebFileLocation returning InputWebFileLocation."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputWebFileLocation"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc239d686"
---

## Signature

```tl
inputWebFileLocation#c239d686 url:string access_hash:long = InputWebFileLocation;
```

## Result type

`InputWebFileLocation`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |
| access_hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputWebFileLocation
```

Public access: `miniproto.raw.types.InputWebFileLocation`.

## Result family

[`InputWebFileLocation`](/reference/telegram/types/results/input-web-file-location/)

## Relationships

- Result family: [`InputWebFileLocation`](/reference/telegram/types/results/input-web-file-location/)
- Related constructors: [`inputWebFileAudioAlbumThumbLocation`](/reference/telegram/types/base/input-web-file-audio-album-thumb-location/), [`inputWebFileGeoPointLocation`](/reference/telegram/types/base/input-web-file-geo-point-location/)
- Accepted by: [`upload.getWebFile()`](/reference/telegram/functions/upload/get-web-file/)

[Schema sources](/reference/telegram/#provenance)
