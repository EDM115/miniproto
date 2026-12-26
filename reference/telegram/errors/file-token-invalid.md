# FILE_TOKEN_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/file-token-invalid/

The master DC did not accept the `file_token` (e.g., the token has expired). Continue downloading the file from the master DC using upload.getFile.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`upload.getCdnFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-cdn-file.md), [`upload.getCdnFileHashes()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-cdn-file-hashes.md), [`upload.reuploadCdnFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/reupload-cdn-file.md)

## Python error class

```python
from miniproto.errors import FileTokenInvalid
```

Public access: `miniproto.errors.FileTokenInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
