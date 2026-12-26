---
title: "MESSAGE_NOT_READ_YET"
description: "The specified message wasn't read yet."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MESSAGE_NOT_READ_YET"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified message wasn't read yet.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getOutboxReadDate()`](/reference/telegram/functions/messages/get-outbox-read-date/)

## Python error class

```python
from miniproto.errors import MessageNotReadYet
```

Public access: `miniproto.errors.MessageNotReadYet`.

[Schema sources](/reference/telegram/#provenance)
