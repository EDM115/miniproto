---
title: "MESSAGE_DELETE_FORBIDDEN"
description: "You can't delete one of the messages you tried to delete, most likely because it is a service message."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:MESSAGE_DELETE_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't delete one of the messages you tried to delete, most likely because it is a service message.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`channels.deleteMessages()`](/reference/telegram/functions/channels/delete-messages/), [`messages.deleteMessages()`](/reference/telegram/functions/messages/delete-messages/), [`messages.deleteScheduledMessages()`](/reference/telegram/functions/messages/delete-scheduled-messages/)

## Python error class

```python
from miniproto.errors import MessageDeleteForbidden
```

Public access: `miniproto.errors.MessageDeleteForbidden`.

[Schema sources](/reference/telegram/#provenance)
