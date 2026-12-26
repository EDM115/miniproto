---
title: "POLL_OPTION_INVALID"
description: "Invalid poll option provided."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:POLL_OPTION_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Invalid poll option provided.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/)

## Python error class

```python
from miniproto.errors import PollOptionInvalid
```

Public access: `miniproto.errors.PollOptionInvalid`.

[Schema sources](/reference/telegram/#provenance)
