---
title: "MESSAGE_POLL_CLOSED"
description: "Poll closed."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MESSAGE_POLL_CLOSED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Poll closed.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendVote()`](/reference/telegram/functions/messages/send-vote/)

## Python error class

```python
from miniproto.errors import MessagePollClosed
```

Public access: `miniproto.errors.MessagePollClosed`.

[Schema sources](/reference/telegram/#provenance)
