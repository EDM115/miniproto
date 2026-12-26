---
title: "inputWebFileAudioAlbumThumbLocation"
description: "Telegram type inputWebFileAudioAlbumThumbLocation returning InputWebFileLocation."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputWebFileAudioAlbumThumbLocation"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf46fe924"
---

## Signature

```tl
inputWebFileAudioAlbumThumbLocation#f46fe924 flags:# small:flags.2?true document:flags.0?InputDocument title:flags.1?string performer:flags.1?string = InputWebFileLocation;
```

## Result type

`InputWebFileLocation`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| small | flags.2?true | flags.2 | — |  |
| document | flags.0?InputDocument | flags.0 | — |  |
| title | flags.1?string | flags.1 | — |  |
| performer | flags.1?string | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| small | 2 | Controlled by `flags`; present when this bit is set. |
| document | 0 | Controlled by `flags`; present when this bit is set. |
| title | 1 | Controlled by `flags`; present when this bit is set. |
| performer | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputWebFileAudioAlbumThumbLocation
```

Public access: `miniproto.raw.types.InputWebFileAudioAlbumThumbLocation`.

## Result family

[`InputWebFileLocation`](/reference/telegram/types/results/input-web-file-location/)

## Relationships

- Result family: [`InputWebFileLocation`](/reference/telegram/types/results/input-web-file-location/)
- Related constructors: [`inputWebFileGeoPointLocation`](/reference/telegram/types/base/input-web-file-geo-point-location/), [`inputWebFileLocation`](/reference/telegram/types/base/input-web-file-location/)
- Accepted by: [`upload.getWebFile()`](/reference/telegram/functions/upload/get-web-file/)

[Schema sources](/reference/telegram/#provenance)
