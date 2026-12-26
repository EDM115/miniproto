---
title: "CHAT_INVITE_PERMANENT"
description: "You can't set an expiration date on permanent invite links."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHAT_INVITE_PERMANENT"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't set an expiration date on permanent invite links.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editExportedChatInvite()`](/reference/telegram/functions/messages/edit-exported-chat-invite/)

## Python error class

```python
from miniproto.errors import ChatInvitePermanent
```

Public access: `miniproto.errors.ChatInvitePermanent`.

[Schema sources](/reference/telegram/#provenance)
