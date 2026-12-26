---
title: "TOPIC_CLOSED"
description: "This topic was closed, you can't send messages to it anymore."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:TOPIC_CLOSED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This topic was closed, you can't send messages to it anymore.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/)

## Python error class

```python
from miniproto.errors import TopicClosed406
```

Public access: `miniproto.errors.TopicClosed406`.

[Schema sources](/reference/telegram/#provenance)
