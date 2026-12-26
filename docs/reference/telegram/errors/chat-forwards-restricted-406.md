---
title: "CHAT_FORWARDS_RESTRICTED"
description: "You can't forward messages from a protected chat."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:CHAT_FORWARDS_RESTRICTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't forward messages from a protected chat.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/)

## Python error class

```python
from miniproto.errors import ChatForwardsRestricted406
```

Public access: `miniproto.errors.ChatForwardsRestricted406`.

[Schema sources](/reference/telegram/#provenance)
