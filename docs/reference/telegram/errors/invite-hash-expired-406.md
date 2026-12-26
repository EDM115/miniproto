---
title: "INVITE_HASH_EXPIRED"
description: "The invite link has expired."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:INVITE_HASH_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The invite link has expired.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`channels.joinChannel()`](/reference/telegram/functions/channels/join-channel/), [`invokeWithLayer()`](/reference/telegram/functions/base/invoke-with-layer/), [`messages.checkChatInvite()`](/reference/telegram/functions/messages/check-chat-invite/), [`messages.importChatInvite()`](/reference/telegram/functions/messages/import-chat-invite/)

## Python error class

```python
from miniproto.errors import InviteHashExpired406
```

Public access: `miniproto.errors.InviteHashExpired406`.

[Schema sources](/reference/telegram/#provenance)
