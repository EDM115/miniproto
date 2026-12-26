---
title: "RAISE_HAND_FORBIDDEN"
description: "You cannot raise your hand."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:RAISE_HAND_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You cannot raise your hand.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.editGroupCallParticipant()`](/reference/telegram/functions/phone/edit-group-call-participant/)

## Python error class

```python
from miniproto.errors import RaiseHandForbidden
```

Public access: `miniproto.errors.RaiseHandForbidden`.

[Schema sources](/reference/telegram/#provenance)
