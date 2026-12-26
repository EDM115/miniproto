---
title: "videoSizeStickerMarkup"
description: "Telegram type videoSizeStickerMarkup returning VideoSize."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "videoSizeStickerMarkup"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0da082fe"
---

## Signature

```tl
videoSizeStickerMarkup#0da082fe stickerset:InputStickerSet sticker_id:long background_colors:Vector<int> = VideoSize;
```

## Result type

`VideoSize`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| stickerset | InputStickerSet | — | — |  |
| sticker_id | long | — | — |  |
| background_colors | Vector<int> | — | — |  |

## Python binding

```python
from miniproto.raw.types import VideoSizeStickerMarkup
```

Public access: `miniproto.raw.types.VideoSizeStickerMarkup`.

## Result family

[`VideoSize`](/reference/telegram/types/results/video-size/)

## Relationships

- Result family: [`VideoSize`](/reference/telegram/types/results/video-size/)
- Related constructors: [`videoSize`](/reference/telegram/types/base/video-size/), [`videoSizeEmojiMarkup`](/reference/telegram/types/base/video-size-emoji-markup/)
- Accepted by: [`photos.uploadContactProfilePhoto()`](/reference/telegram/functions/photos/upload-contact-profile-photo/), [`photos.uploadProfilePhoto()`](/reference/telegram/functions/photos/upload-profile-photo/), [`document`](/reference/telegram/types/base/document/), [`inputChatUploadedPhoto`](/reference/telegram/types/base/input-chat-uploaded-photo/), [`photo`](/reference/telegram/types/base/photo/)

[Schema sources](/reference/telegram/#provenance)
