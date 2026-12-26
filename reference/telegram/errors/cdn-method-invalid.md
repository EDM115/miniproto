# CDN_METHOD_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/cdn-method-invalid/

You can't call this method in a CDN DC.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`invokeWithLayer()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-layer.md), [`updates.getDifference()`](https://edm115.github.io/miniproto/reference/telegram/functions/updates/get-difference.md), [`upload.getCdnFileHashes()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-cdn-file-hashes.md), [`upload.getFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-file.md), [`upload.reuploadCdnFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/reupload-cdn-file.md)

## Python error class

```python
from miniproto.errors import CdnMethodInvalid
```

Public access: `miniproto.errors.CdnMethodInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
