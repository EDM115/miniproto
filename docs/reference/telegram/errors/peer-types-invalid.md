---
title: "PEER_TYPES_INVALID"
description: "The passed [keyboardButtonSwitchInline](https://core.telegram.org/constructor/keyboardButtonSwitchInline).`peer_types` field is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PEER_TYPES_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The passed [keyboardButtonSwitchInline](https://core.telegram.org/constructor/keyboardButtonSwitchInline).`peer_types` field is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/)

## Python error class

```python
from miniproto.errors import PeerTypesInvalid
```

Public access: `miniproto.errors.PeerTypesInvalid`.

[Schema sources](/reference/telegram/#provenance)
