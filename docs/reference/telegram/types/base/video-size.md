---
title: "videoSize"
description: "Telegram type videoSize returning VideoSize."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "videoSize"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xde33b094"
---

## Signature

```tl
videoSize#de33b094 flags:# type:string w:int h:int size:int video_start_ts:flags.0?double = VideoSize;
```

## Result type

`VideoSize`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| type | string | — | — |  |
| w | int | — | — |  |
| h | int | — | — |  |
| size | int | — | — |  |
| video_start_ts | flags.0?double | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| video_start_ts | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import VideoSize
```

Public access: `miniproto.raw.types.VideoSize`.

## Result family

[`VideoSize`](/reference/telegram/types/results/video-size/)

## Relationships

- Result family: [`VideoSize`](/reference/telegram/types/results/video-size/)
- Related constructors: [`videoSizeEmojiMarkup`](/reference/telegram/types/base/video-size-emoji-markup/), [`videoSizeStickerMarkup`](/reference/telegram/types/base/video-size-sticker-markup/)
- Accepted by: [`photos.uploadContactProfilePhoto()`](/reference/telegram/functions/photos/upload-contact-profile-photo/), [`photos.uploadProfilePhoto()`](/reference/telegram/functions/photos/upload-profile-photo/), [`document`](/reference/telegram/types/base/document/), [`inputChatUploadedPhoto`](/reference/telegram/types/base/input-chat-uploaded-photo/), [`photo`](/reference/telegram/types/base/photo/)

[Schema sources](/reference/telegram/#provenance)
