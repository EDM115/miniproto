# FILE_PARTS_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/file-parts-invalid/

The number of file parts is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editPhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-photo.md), [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.uploadMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-media.md), [`photos.updateProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/update-profile-photo.md), [`photos.uploadProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/upload-profile-photo.md), [`upload.saveBigFilePart()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/save-big-file-part.md)

## Python error class

```python
from miniproto.errors import FilePartsInvalid
```

Public access: `miniproto.errors.FilePartsInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
