---
title: "CALL_ALREADY_ACCEPTED"
description: "The call was already accepted."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CALL_ALREADY_ACCEPTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The call was already accepted.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.acceptCall()`](/reference/telegram/functions/phone/accept-call/), [`phone.discardCall()`](/reference/telegram/functions/phone/discard-call/)

## Python error class

```python
from miniproto.errors import CallAlreadyAccepted
```

Public access: `miniproto.errors.CallAlreadyAccepted`.

[Schema sources](/reference/telegram/#provenance)
