---
title: "SUGGESTED_POST_PEER_INVALID"
description: "You cannot send suggested posts to non-[monoforum](https://core.telegram.org/api/monoforum) peers."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SUGGESTED_POST_PEER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You cannot send suggested posts to non-[monoforum](https://core.telegram.org/api/monoforum) peers.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/)

## Python error class

```python
from miniproto.errors import SuggestedPostPeerInvalid
```

Public access: `miniproto.errors.SuggestedPostPeerInvalid`.

[Schema sources](/reference/telegram/#provenance)
