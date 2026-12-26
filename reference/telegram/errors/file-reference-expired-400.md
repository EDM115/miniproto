# FILE_REFERENCE_EXPIRED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/file-reference-expired-400/

File reference expired, it must be refetched as described in [the documentation](https://core.telegram.org/api/file-references).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`upload.getFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-file.md)

## Python error class

```python
from miniproto.errors import FileReferenceExpired
```

Public access: `miniproto.errors.FileReferenceExpired`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
