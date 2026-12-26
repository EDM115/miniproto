---
title: "videoSizeEmojiMarkup"
description: "Telegram type videoSizeEmojiMarkup returning VideoSize."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "videoSizeEmojiMarkup"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf85c413c"
---

## Signature

```tl
videoSizeEmojiMarkup#f85c413c emoji_id:long background_colors:Vector<int> = VideoSize;
```

## Result type

`VideoSize`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| emoji_id | long | — | — |  |
| background_colors | Vector<int> | — | — |  |

## Python binding

```python
from miniproto.raw.types import VideoSizeEmojiMarkup
```

Public access: `miniproto.raw.types.VideoSizeEmojiMarkup`.

## Result family

[`VideoSize`](/reference/telegram/types/results/video-size/)

## Relationships

- Result family: [`VideoSize`](/reference/telegram/types/results/video-size/)
- Related constructors: [`videoSize`](/reference/telegram/types/base/video-size/), [`videoSizeStickerMarkup`](/reference/telegram/types/base/video-size-sticker-markup/)
- Accepted by: [`photos.uploadContactProfilePhoto()`](/reference/telegram/functions/photos/upload-contact-profile-photo/), [`photos.uploadProfilePhoto()`](/reference/telegram/functions/photos/upload-profile-photo/), [`document`](/reference/telegram/types/base/document/), [`inputChatUploadedPhoto`](/reference/telegram/types/base/input-chat-uploaded-photo/), [`photo`](/reference/telegram/types/base/photo/)

[Schema sources](/reference/telegram/#provenance)
