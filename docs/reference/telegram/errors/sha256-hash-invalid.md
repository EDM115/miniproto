---
title: "SHA256_HASH_INVALID"
description: "The provided SHA256 hash is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SHA256_HASH_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided SHA256 hash is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getDocumentByHash()`](/reference/telegram/functions/messages/get-document-by-hash/)

## Python error class

```python
from miniproto.errors import Sha256HashInvalid
```

Public access: `miniproto.errors.Sha256HashInvalid`.

[Schema sources](/reference/telegram/#provenance)
