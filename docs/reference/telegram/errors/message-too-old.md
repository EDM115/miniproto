---
title: "MESSAGE_TOO_OLD"
description: "The message is too old, the requested information is not available."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MESSAGE_TOO_OLD"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The message is too old, the requested information is not available.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getOutboxReadDate()`](/reference/telegram/functions/messages/get-outbox-read-date/)

## Python error class

```python
from miniproto.errors import MessageTooOld
```

Public access: `miniproto.errors.MessageTooOld`.

[Schema sources](/reference/telegram/#provenance)
