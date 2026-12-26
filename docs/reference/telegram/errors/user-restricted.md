---
title: "USER_RESTRICTED"
description: "You're spamreported, you can't create channels or chats."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:USER_RESTRICTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You're spamreported, you can't create channels or chats.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`channels.createChannel()`](/reference/telegram/functions/channels/create-channel/), [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/), [`messages.createChat()`](/reference/telegram/functions/messages/create-chat/)

## Python error class

```python
from miniproto.errors import UserRestricted
```

Public access: `miniproto.errors.UserRestricted`.

[Schema sources](/reference/telegram/#provenance)
