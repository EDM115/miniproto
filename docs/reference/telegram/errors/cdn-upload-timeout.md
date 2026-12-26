---
title: "CDN_UPLOAD_TIMEOUT"
description: "A server-side timeout occurred while reuploading the file to the CDN DC."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "500:CDN_UPLOAD_TIMEOUT"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A server-side timeout occurred while reuploading the file to the CDN DC.

## Error details

- code: 500
- parameterized: no
- mapped methods: [`upload.reuploadCdnFile()`](/reference/telegram/functions/upload/reupload-cdn-file/)

## Python error class

```python
from miniproto.errors import CdnUploadTimeout
```

Public access: `miniproto.errors.CdnUploadTimeout`.

[Schema sources](/reference/telegram/#provenance)
