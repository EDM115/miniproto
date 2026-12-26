# videoSizeStickerMarkup

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/video-size-sticker-markup/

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

[`VideoSize`](https://edm115.github.io/miniproto/reference/telegram/types/results/video-size.md)

## Relationships

- Result family: [`VideoSize`](https://edm115.github.io/miniproto/reference/telegram/types/results/video-size.md)
- Related constructors: [`videoSize`](https://edm115.github.io/miniproto/reference/telegram/types/base/video-size.md), [`videoSizeEmojiMarkup`](https://edm115.github.io/miniproto/reference/telegram/types/base/video-size-emoji-markup.md)
- Accepted by: [`photos.uploadContactProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/upload-contact-profile-photo.md), [`photos.uploadProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/upload-profile-photo.md), [`document`](https://edm115.github.io/miniproto/reference/telegram/types/base/document.md), [`inputChatUploadedPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-chat-uploaded-photo.md), [`photo`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
