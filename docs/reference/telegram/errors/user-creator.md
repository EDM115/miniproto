---
title: "USER_CREATOR"
description: "For channels.editAdmin: you've tried to edit the admin rights of the owner, but you're not the owner; for channels.leaveChannel: you can't leave this channel, because you're its creator."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USER_CREATOR"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

For channels.editAdmin: you've tried to edit the admin rights of the owner, but you're not the owner; for channels.leaveChannel: you can't leave this channel, because you're its creator.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/), [`channels.leaveChannel()`](/reference/telegram/functions/channels/leave-channel/)

## Python error class

```python
from miniproto.errors import UserCreator
```

Public access: `miniproto.errors.UserCreator`.

[Schema sources](/reference/telegram/#provenance)
