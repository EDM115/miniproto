---
title: "USER_BANNED_IN_CHANNEL"
description: "You're banned from sending messages in supergroups/channels."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:USER_BANNED_IN_CHANNEL"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You're banned from sending messages in supergroups/channels.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.sendReaction()`](/reference/telegram/functions/messages/send-reaction/)

## Python error class

```python
from miniproto.errors import UserBannedInChannel403
```

Public access: `miniproto.errors.UserBannedInChannel403`.

[Schema sources](/reference/telegram/#provenance)
