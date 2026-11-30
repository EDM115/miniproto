---
title: "documentAttributeVideo"
description: "Telegram type documentAttributeVideo returning DocumentAttribute."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "documentAttributeVideo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x43c57c48"
---

## Signature

```tl
documentAttributeVideo#43c57c48 flags:# round_message:flags.0?true supports_streaming:flags.1?true nosound:flags.3?true duration:double w:int h:int preload_prefix_size:flags.2?int video_start_ts:flags.4?double video_codec:flags.5?string = DocumentAttribute;
```

## Result type

`DocumentAttribute`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| round_message | flags.0?true | flags.0 | — |  |
| supports_streaming | flags.1?true | flags.1 | — |  |
| nosound | flags.3?true | flags.3 | — |  |
| duration | double | — | — |  |
| w | int | — | — |  |
| h | int | — | — |  |
| preload_prefix_size | flags.2?int | flags.2 | — |  |
| video_start_ts | flags.4?double | flags.4 | — |  |
| video_codec | flags.5?string | flags.5 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| round_message | 0 | Controlled by `flags`; present when this bit is set. |
| supports_streaming | 1 | Controlled by `flags`; present when this bit is set. |
| nosound | 3 | Controlled by `flags`; present when this bit is set. |
| preload_prefix_size | 2 | Controlled by `flags`; present when this bit is set. |
| video_start_ts | 4 | Controlled by `flags`; present when this bit is set. |
| video_codec | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import DocumentAttributeVideo
```

Public access: `miniproto.raw.types.DocumentAttributeVideo`.

## Result family

[`DocumentAttribute`](/reference/telegram/types/results/document-attribute/)

## Relationships

- Result family: [`DocumentAttribute`](/reference/telegram/types/results/document-attribute/)
- Related constructors: [`documentAttributeAnimated`](/reference/telegram/types/base/document-attribute-animated/), [`documentAttributeAudio`](/reference/telegram/types/base/document-attribute-audio/), [`documentAttributeCustomEmoji`](/reference/telegram/types/base/document-attribute-custom-emoji/), [`documentAttributeFilename`](/reference/telegram/types/base/document-attribute-filename/), [`documentAttributeHasStickers`](/reference/telegram/types/base/document-attribute-has-stickers/), [`documentAttributeImageSize`](/reference/telegram/types/base/document-attribute-image-size/), [`documentAttributeSticker`](/reference/telegram/types/base/document-attribute-sticker/)
- Accepted by: [`document`](/reference/telegram/types/base/document/), [`inputMediaUploadedDocument`](/reference/telegram/types/base/input-media-uploaded-document/), [`inputWebDocument`](/reference/telegram/types/base/input-web-document/), [`webDocument`](/reference/telegram/types/base/web-document/), [`webDocumentNoProxy`](/reference/telegram/types/base/web-document-no-proxy/)

[Schema sources](/reference/telegram/#provenance)
