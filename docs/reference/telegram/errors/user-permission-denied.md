---
title: "USER_PERMISSION_DENIED"
description: "The user hasn't granted or has revoked the bot's access to change their emoji status using [bots.toggleUserEmojiStatusPermission](https://core.telegram.org/method/bots.toggleUserEmojiStatusPermission)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:USER_PERMISSION_DENIED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The user hasn't granted or has revoked the bot's access to change their emoji status using [bots.toggleUserEmojiStatusPermission](https://core.telegram.org/method/bots.toggleUserEmojiStatusPermission).

## Error details

- code: 403
- parameterized: no
- mapped methods: [`bots.updateUserEmojiStatus()`](/reference/telegram/functions/bots/update-user-emoji-status/)

## Python error class

```python
from miniproto.errors import UserPermissionDenied
```

Public access: `miniproto.errors.UserPermissionDenied`.

[Schema sources](/reference/telegram/#provenance)
