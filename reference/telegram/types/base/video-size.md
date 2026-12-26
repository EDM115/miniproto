# videoSize

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/video-size/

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

[`VideoSize`](https://edm115.github.io/miniproto/reference/telegram/types/results/video-size.md)

## Relationships

- Result family: [`VideoSize`](https://edm115.github.io/miniproto/reference/telegram/types/results/video-size.md)
- Related constructors: [`videoSizeEmojiMarkup`](https://edm115.github.io/miniproto/reference/telegram/types/base/video-size-emoji-markup.md), [`videoSizeStickerMarkup`](https://edm115.github.io/miniproto/reference/telegram/types/base/video-size-sticker-markup.md)
- Accepted by: [`photos.uploadContactProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/upload-contact-profile-photo.md), [`photos.uploadProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/upload-profile-photo.md), [`document`](https://edm115.github.io/miniproto/reference/telegram/types/base/document.md), [`inputChatUploadedPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-chat-uploaded-photo.md), [`photo`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
