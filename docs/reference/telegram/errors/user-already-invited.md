---
title: "USER_ALREADY_INVITED"
description: "You have already invited this user."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USER_ALREADY_INVITED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You have already invited this user.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.inviteToGroupCall()`](/reference/telegram/functions/phone/invite-to-group-call/)

## Python error class

```python
from miniproto.errors import UserAlreadyInvited
```

Public access: `miniproto.errors.UserAlreadyInvited`.

[Schema sources](/reference/telegram/#provenance)
