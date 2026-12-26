# FILE_REFERENCE_%d_EXPIRED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/file-reference-expired/

The file reference of the media file at index %d in the passed media array expired, it [must be refreshed as specified in the documentation](https://core.telegram.org/api/file-references). .

## Error details

- code: 400
- parameterized: yes
- mapped methods: [`messages.sendMultiMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-multi-media.md)

## Python error class

```python
from miniproto.errors import FileReferenceExpiredValue
```

Public access: `miniproto.errors.FileReferenceExpiredValue`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
