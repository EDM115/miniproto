---
title: "REPLY_TO_USER_INVALID"
description: "The replied-to user is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:REPLY_TO_USER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The replied-to user is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/)

## Python error class

```python
from miniproto.errors import ReplyToUserInvalid
```

Public access: `miniproto.errors.ReplyToUserInvalid`.

[Schema sources](/reference/telegram/#provenance)
