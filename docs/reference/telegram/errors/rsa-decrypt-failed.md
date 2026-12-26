---
title: "RSA_DECRYPT_FAILED"
description: "Internal RSA decryption failed."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:RSA_DECRYPT_FAILED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Internal RSA decryption failed.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`upload.getCdnFileHashes()`](/reference/telegram/functions/upload/get-cdn-file-hashes/), [`upload.reuploadCdnFile()`](/reference/telegram/functions/upload/reupload-cdn-file/)

## Python error class

```python
from miniproto.errors import RsaDecryptFailed
```

Public access: `miniproto.errors.RsaDecryptFailed`.

[Schema sources](/reference/telegram/#provenance)
