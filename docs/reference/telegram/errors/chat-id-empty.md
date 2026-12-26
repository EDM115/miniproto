---
title: "CHAT_ID_EMPTY"
description: "The provided chat ID is empty."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHAT_ID_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided chat ID is empty.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.discardEncryption()`](/reference/telegram/functions/messages/discard-encryption/)

## Python error class

```python
from miniproto.errors import ChatIdEmpty
```

Public access: `miniproto.errors.ChatIdEmpty`.

[Schema sources](/reference/telegram/#provenance)
