---
title: "ADMIN_ID_INVALID"
description: "The specified admin ID is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:ADMIN_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified admin ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.deleteRevokedExportedChatInvites()`](/reference/telegram/functions/messages/delete-revoked-exported-chat-invites/), [`messages.getExportedChatInvites()`](/reference/telegram/functions/messages/get-exported-chat-invites/)

## Python error class

```python
from miniproto.errors import AdminIdInvalid
```

Public access: `miniproto.errors.AdminIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
