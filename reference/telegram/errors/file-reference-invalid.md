# FILE_REFERENCE_%d_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/file-reference-invalid/

The [file reference](https://core.telegram.org/api/file-references) of the media file at index %d in the passed media array is invalid.

## Error details

- code: 400
- parameterized: yes
- mapped methods: [`messages.sendMultiMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-multi-media.md)

## Python error class

```python
from miniproto.errors import FileReferenceInvalidValue
```

Public access: `miniproto.errors.FileReferenceInvalidValue`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
