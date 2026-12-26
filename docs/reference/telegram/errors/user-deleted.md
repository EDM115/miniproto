---
title: "USER_DELETED"
description: "You can't send this secret message because the other participant deleted their account."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:USER_DELETED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't send this secret message because the other participant deleted their account.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.sendEncryptedService()`](/reference/telegram/functions/messages/send-encrypted-service/)

## Python error class

```python
from miniproto.errors import UserDeleted
```

Public access: `miniproto.errors.UserDeleted`.

[Schema sources](/reference/telegram/#provenance)
