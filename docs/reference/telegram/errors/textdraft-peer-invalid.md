---
title: "TEXTDRAFT_PEER_INVALID"
description: "sendMessageTextDraftAction can only be used in private 1-on-1 chats."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TEXTDRAFT_PEER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

sendMessageTextDraftAction can only be used in private 1-on-1 chats.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.setTyping()`](/reference/telegram/functions/messages/set-typing/)

## Python error class

```python
from miniproto.errors import TextdraftPeerInvalid
```

Public access: `miniproto.errors.TextdraftPeerInvalid`.

[Schema sources](/reference/telegram/#provenance)
