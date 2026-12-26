---
title: "CHAT_TOO_BIG"
description: "This method is not available for groups with more than `chat_read_mark_size_threshold` members, [see client configuration &raquo;](https://core.telegram.org/api/config#client-configuration)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHAT_TOO_BIG"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This method is not available for groups with more than `chat_read_mark_size_threshold` members, [see client configuration &raquo;](https://core.telegram.org/api/config#client-configuration).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getMessageReadParticipants()`](/reference/telegram/functions/messages/get-message-read-participants/), `messages.getMessagesReadParticipants` (unavailable in this API snapshot)

## Python error class

```python
from miniproto.errors import ChatTooBig
```

Public access: `miniproto.errors.ChatTooBig`.

[Schema sources](/reference/telegram/#provenance)
