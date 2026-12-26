---
title: "INVITE_REQUEST_SENT"
description: "You have successfully requested to join this chat or channel."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:INVITE_REQUEST_SENT"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You have successfully requested to join this chat or channel.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.joinChannel()`](/reference/telegram/functions/channels/join-channel/), [`messages.importChatInvite()`](/reference/telegram/functions/messages/import-chat-invite/)

## Python error class

```python
from miniproto.errors import InviteRequestSent
```

Public access: `miniproto.errors.InviteRequestSent`.

[Schema sources](/reference/telegram/#provenance)
