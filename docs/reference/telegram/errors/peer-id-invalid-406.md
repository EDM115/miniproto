---
title: "PEER_ID_INVALID"
description: "The provided peer id is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:PEER_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided peer id is invalid.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/), [`messages.setTyping()`](/reference/telegram/functions/messages/set-typing/)

## Python error class

```python
from miniproto.errors import PeerIdInvalid406
```

Public access: `miniproto.errors.PeerIdInvalid406`.

[Schema sources](/reference/telegram/#provenance)
