# inputChatUploadedPhoto

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-chat-uploaded-photo/

## Signature

```tl
inputChatUploadedPhoto#bdcdaec0 flags:# file:flags.0?InputFile video:flags.1?InputFile video_start_ts:flags.2?double video_emoji_markup:flags.3?VideoSize = InputChatPhoto;
```

## Result type

`InputChatPhoto`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| file | flags.0?InputFile | flags.0 | — |  |
| video | flags.1?InputFile | flags.1 | — |  |
| video_start_ts | flags.2?double | flags.2 | — |  |
| video_emoji_markup | flags.3?VideoSize | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| file | 0 | Controlled by `flags`; present when this bit is set. |
| video | 1 | Controlled by `flags`; present when this bit is set. |
| video_start_ts | 2 | Controlled by `flags`; present when this bit is set. |
| video_emoji_markup | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputChatUploadedPhoto
```

Public access: `miniproto.raw.types.InputChatUploadedPhoto`.

## Result family

[`InputChatPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-chat-photo.md)

## Relationships

- Result family: [`InputChatPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-chat-photo.md)
- Related constructors: [`inputChatPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-chat-photo.md), [`inputChatPhotoEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-chat-photo-empty.md)
- Accepted by: [`channels.editPhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-photo.md), [`messages.editChatPhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-chat-photo.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
