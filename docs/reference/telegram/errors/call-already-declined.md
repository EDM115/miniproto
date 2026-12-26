---
title: "CALL_ALREADY_DECLINED"
description: "The call was already declined."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CALL_ALREADY_DECLINED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The call was already declined.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.acceptCall()`](/reference/telegram/functions/phone/accept-call/), [`phone.confirmCall()`](/reference/telegram/functions/phone/confirm-call/), [`phone.receivedCall()`](/reference/telegram/functions/phone/received-call/)

## Python error class

```python
from miniproto.errors import CallAlreadyDeclined
```

Public access: `miniproto.errors.CallAlreadyDeclined`.

[Schema sources](/reference/telegram/#provenance)
