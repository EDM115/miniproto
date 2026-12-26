---
title: "JOIN_AS_PEER_INVALID"
description: "The specified peer cannot be used to join a group call."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:JOIN_AS_PEER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified peer cannot be used to join a group call.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.joinGroupCall()`](/reference/telegram/functions/phone/join-group-call/), [`phone.saveDefaultGroupCallJoinAs()`](/reference/telegram/functions/phone/save-default-group-call-join-as/)

## Python error class

```python
from miniproto.errors import JoinAsPeerInvalid
```

Public access: `miniproto.errors.JoinAsPeerInvalid`.

[Schema sources](/reference/telegram/#provenance)
