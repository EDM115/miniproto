---
title: "CDN_METHOD_INVALID"
description: "You can't call this method in a CDN DC."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CDN_METHOD_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't call this method in a CDN DC.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`invokeWithLayer()`](/reference/telegram/functions/base/invoke-with-layer/), [`updates.getDifference()`](/reference/telegram/functions/updates/get-difference/), [`upload.getCdnFileHashes()`](/reference/telegram/functions/upload/get-cdn-file-hashes/), [`upload.getFile()`](/reference/telegram/functions/upload/get-file/), [`upload.reuploadCdnFile()`](/reference/telegram/functions/upload/reupload-cdn-file/)

## Python error class

```python
from miniproto.errors import CdnMethodInvalid
```

Public access: `miniproto.errors.CdnMethodInvalid`.

[Schema sources](/reference/telegram/#provenance)
