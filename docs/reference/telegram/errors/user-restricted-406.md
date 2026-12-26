---
title: "USER_RESTRICTED"
description: "You're spamreported, you can't create channels or chats."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:USER_RESTRICTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You're spamreported, you can't create channels or chats.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`channels.createChannel()`](/reference/telegram/functions/channels/create-channel/), [`messages.createChat()`](/reference/telegram/functions/messages/create-chat/)

## Python error class

```python
from miniproto.errors import UserRestricted406
```

Public access: `miniproto.errors.UserRestricted406`.

[Schema sources](/reference/telegram/#provenance)
