---
title: "USER_KICKED"
description: "This user was kicked from this supergroup/channel."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USER_KICKED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This user was kicked from this supergroup/channel.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/), [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/)

## Python error class

```python
from miniproto.errors import UserKicked
```

Public access: `miniproto.errors.UserKicked`.

[Schema sources](/reference/telegram/#provenance)
