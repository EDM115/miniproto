---
title: "MESSAGE_IDS_EMPTY"
description: "No message ids were provided."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MESSAGE_IDS_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

No message ids were provided.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.getMessages()`](/reference/telegram/functions/channels/get-messages/), [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/)

## Python error class

```python
from miniproto.errors import MessageIdsEmpty
```

Public access: `miniproto.errors.MessageIdsEmpty`.

[Schema sources](/reference/telegram/#provenance)
