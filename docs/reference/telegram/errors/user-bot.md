---
title: "USER_BOT"
description: "Bots can only be admins in channels."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USER_BOT"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Bots can only be admins in channels.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/)

## Python error class

```python
from miniproto.errors import UserBot
```

Public access: `miniproto.errors.UserBot`.

[Schema sources](/reference/telegram/#provenance)
