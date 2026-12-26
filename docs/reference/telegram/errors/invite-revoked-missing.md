---
title: "INVITE_REVOKED_MISSING"
description: "The specified invite link was already revoked or is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:INVITE_REVOKED_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified invite link was already revoked or is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.deleteExportedChatInvite()`](/reference/telegram/functions/messages/delete-exported-chat-invite/)

## Python error class

```python
from miniproto.errors import InviteRevokedMissing
```

Public access: `miniproto.errors.InviteRevokedMissing`.

[Schema sources](/reference/telegram/#provenance)
