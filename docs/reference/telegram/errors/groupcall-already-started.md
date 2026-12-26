---
title: "GROUPCALL_ALREADY_STARTED"
description: "The groupcall has already started, you can join directly using [phone.joinGroupCall](https://core.telegram.org/method/phone.joinGroupCall)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:GROUPCALL_ALREADY_STARTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The groupcall has already started, you can join directly using [phone.joinGroupCall](https://core.telegram.org/method/phone.joinGroupCall).

## Error details

- code: 403
- parameterized: no
- mapped methods: [`phone.startScheduledGroupCall()`](/reference/telegram/functions/phone/start-scheduled-group-call/), [`phone.toggleGroupCallStartSubscription()`](/reference/telegram/functions/phone/toggle-group-call-start-subscription/)

## Python error class

```python
from miniproto.errors import GroupcallAlreadyStarted
```

Public access: `miniproto.errors.GroupcallAlreadyStarted`.

[Schema sources](/reference/telegram/#provenance)
