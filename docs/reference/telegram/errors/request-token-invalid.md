---
title: "REQUEST_TOKEN_INVALID"
description: "The master DC did not accept the `request_token` from the CDN DC. Continue downloading the file from the master DC using upload.getFile."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:REQUEST_TOKEN_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The master DC did not accept the `request_token` from the CDN DC. Continue downloading the file from the master DC using upload.getFile.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`upload.reuploadCdnFile()`](/reference/telegram/functions/upload/reupload-cdn-file/)

## Python error class

```python
from miniproto.errors import RequestTokenInvalid
```

Public access: `miniproto.errors.RequestTokenInvalid`.

[Schema sources](/reference/telegram/#provenance)
