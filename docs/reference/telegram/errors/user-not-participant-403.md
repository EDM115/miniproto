---
title: "USER_NOT_PARTICIPANT"
description: "You're not a member of this supergroup/channel."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:USER_NOT_PARTICIPANT"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You're not a member of this supergroup/channel.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`phone.inviteToGroupCall()`](/reference/telegram/functions/phone/invite-to-group-call/)

## Python error class

```python
from miniproto.errors import UserNotParticipant403
```

Public access: `miniproto.errors.UserNotParticipant403`.

[Schema sources](/reference/telegram/#provenance)
