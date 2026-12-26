---
title: "BUSINESS_PEER_INVALID"
description: "Messages can't be set to the specified peer through the current [business connection](https://core.telegram.org/api/business#connected-bots)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BUSINESS_PEER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Messages can't be set to the specified peer through the current [business connection](https://core.telegram.org/api/business#connected-bots).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/), [`messages.setTyping()`](/reference/telegram/functions/messages/set-typing/), [`messages.updatePinnedMessage()`](/reference/telegram/functions/messages/update-pinned-message/)

## Python error class

```python
from miniproto.errors import BusinessPeerInvalid
```

Public access: `miniproto.errors.BusinessPeerInvalid`.

[Schema sources](/reference/telegram/#provenance)
