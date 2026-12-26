---
title: "GROUPCALL_ALREADY_DISCARDED"
description: "The group call was already discarded."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:GROUPCALL_ALREADY_DISCARDED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The group call was already discarded.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.createGroupCall()`](/reference/telegram/functions/phone/create-group-call/), [`phone.discardGroupCall()`](/reference/telegram/functions/phone/discard-group-call/), `phone.discardGroupCallRequest` (unavailable in this API snapshot)

## Python error class

```python
from miniproto.errors import GroupcallAlreadyDiscarded
```

Public access: `miniproto.errors.GroupcallAlreadyDiscarded`.

[Schema sources](/reference/telegram/#provenance)
