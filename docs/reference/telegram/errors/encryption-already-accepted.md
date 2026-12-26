---
title: "ENCRYPTION_ALREADY_ACCEPTED"
description: "Secret chat already accepted."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:ENCRYPTION_ALREADY_ACCEPTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Secret chat already accepted.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.acceptEncryption()`](/reference/telegram/functions/messages/accept-encryption/), [`messages.discardEncryption()`](/reference/telegram/functions/messages/discard-encryption/)

## Python error class

```python
from miniproto.errors import EncryptionAlreadyAccepted
```

Public access: `miniproto.errors.EncryptionAlreadyAccepted`.

[Schema sources](/reference/telegram/#provenance)
