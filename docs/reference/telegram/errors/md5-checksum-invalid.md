---
title: "MD5_CHECKSUM_INVALID"
description: "The MD5 checksums do not match."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MD5_CHECKSUM_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The MD5 checksums do not match.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendEncryptedFile()`](/reference/telegram/functions/messages/send-encrypted-file/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/)

## Python error class

```python
from miniproto.errors import Md5ChecksumInvalid
```

Public access: `miniproto.errors.Md5ChecksumInvalid`.

[Schema sources](/reference/telegram/#provenance)
