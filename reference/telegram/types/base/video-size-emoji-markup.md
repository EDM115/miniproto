# videoSizeEmojiMarkup

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/video-size-emoji-markup/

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

[`VideoSize`](https://edm115.github.io/miniproto/reference/telegram/types/results/video-size.md)

## Relationships

- Result family: [`VideoSize`](https://edm115.github.io/miniproto/reference/telegram/types/results/video-size.md)
- Related constructors: [`videoSize`](https://edm115.github.io/miniproto/reference/telegram/types/base/video-size.md), [`videoSizeStickerMarkup`](https://edm115.github.io/miniproto/reference/telegram/types/base/video-size-sticker-markup.md)
- Accepted by: [`photos.uploadContactProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/upload-contact-profile-photo.md), [`photos.uploadProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/upload-profile-photo.md), [`document`](https://edm115.github.io/miniproto/reference/telegram/types/base/document.md), [`inputChatUploadedPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-chat-uploaded-photo.md), [`photo`](https://edm115.github.io/miniproto/reference/telegram/types/base/photo.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
