---
title: "REPLY_TO_MONOFORUM_PEER_INVALID"
description: "The specified inputReplyToMonoForum.monoforum_peer_id is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:REPLY_TO_MONOFORUM_PEER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified inputReplyToMonoForum.monoforum_peer_id is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/)

## Python error class

```python
from miniproto.errors import ReplyToMonoforumPeerInvalid
```

Public access: `miniproto.errors.ReplyToMonoforumPeerInvalid`.

[Schema sources](/reference/telegram/#provenance)
