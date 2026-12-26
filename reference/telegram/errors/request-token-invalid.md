# REQUEST_TOKEN_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/request-token-invalid/

The master DC did not accept the `request_token` from the CDN DC. Continue downloading the file from the master DC using upload.getFile.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`upload.reuploadCdnFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/reupload-cdn-file.md)

## Python error class

```python
from miniproto.errors import RequestTokenInvalid
```

Public access: `miniproto.errors.RequestTokenInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
