---
title: "INVITE_HASH_INVALID"
description: "The invite hash is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:INVITE_HASH_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The invite hash is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.joinChannel()`](/reference/telegram/functions/channels/join-channel/), [`messages.checkChatInvite()`](/reference/telegram/functions/messages/check-chat-invite/), [`messages.importChatInvite()`](/reference/telegram/functions/messages/import-chat-invite/)

## Python error class

```python
from miniproto.errors import InviteHashInvalid
```

Public access: `miniproto.errors.InviteHashInvalid`.

[Schema sources](/reference/telegram/#provenance)
