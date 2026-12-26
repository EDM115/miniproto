---
title: "GROUPCALL_JOIN_MISSING"
description: "You haven't joined this group call."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:GROUPCALL_JOIN_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You haven't joined this group call.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.checkGroupCall()`](/reference/telegram/functions/phone/check-group-call/), [`phone.getGroupCallStreamChannels()`](/reference/telegram/functions/phone/get-group-call-stream-channels/), [`phone.sendGroupCallMessage()`](/reference/telegram/functions/phone/send-group-call-message/)

## Python error class

```python
from miniproto.errors import GroupcallJoinMissing
```

Public access: `miniproto.errors.GroupcallJoinMissing`.

[Schema sources](/reference/telegram/#provenance)
