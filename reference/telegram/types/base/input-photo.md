# inputPhoto

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-photo/

## Signature

```tl
inputPhoto#3bb3b94a id:long access_hash:long file_reference:bytes = InputPhoto;
```

## Result type

`InputPhoto`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| file_reference | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputPhoto
```

Public access: `miniproto.raw.types.InputPhoto`.

## Result family

[`InputPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-photo.md)

## Relationships

- Result family: [`InputPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-photo.md)
- Related constructors: [`inputPhotoEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-photo-empty.md)
- Accepted by: [`account.reportProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/report-profile-photo.md), [`photos.deletePhotos()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/delete-photos.md), [`photos.updateProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/update-profile-photo.md), [`inputBotInlineResultPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result-photo.md), [`inputChatPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-chat-photo.md), [`inputMediaDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-document.md), [`inputMediaDocumentExternal`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-document-external.md), [`inputMediaPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-photo.md), [`inputMediaUploadedDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-uploaded-document.md), [`inputRichFilePhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-rich-file-photo.md), [`inputRichMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-rich-message.md), [`inputStickeredMediaPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-stickered-media-photo.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
