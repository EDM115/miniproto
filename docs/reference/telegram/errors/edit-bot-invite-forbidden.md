---
title: "EDIT_BOT_INVITE_FORBIDDEN"
description: "Normal users can't edit invites that were created by bots."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:EDIT_BOT_INVITE_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Normal users can't edit invites that were created by bots.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.editExportedChatInvite()`](/reference/telegram/functions/messages/edit-exported-chat-invite/)

## Python error class

```python
from miniproto.errors import EditBotInviteForbidden
```

Public access: `miniproto.errors.EditBotInviteForbidden`.

[Schema sources](/reference/telegram/#provenance)
