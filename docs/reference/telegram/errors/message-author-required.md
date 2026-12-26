---
title: "MESSAGE_AUTHOR_REQUIRED"
description: "Message author required."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:MESSAGE_AUTHOR_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Message author required.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.getMessageEditData()`](/reference/telegram/functions/messages/get-message-edit-data/)

## Python error class

```python
from miniproto.errors import MessageAuthorRequired
```

Public access: `miniproto.errors.MessageAuthorRequired`.

[Schema sources](/reference/telegram/#provenance)
