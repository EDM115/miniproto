---
title: "TOPIC_CLOSED"
description: "This topic was closed, you can't send messages to it anymore."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TOPIC_CLOSED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This topic was closed, you can't send messages to it anymore.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/)

## Python error class

```python
from miniproto.errors import TopicClosed
```

Public access: `miniproto.errors.TopicClosed`.

[Schema sources](/reference/telegram/#provenance)
