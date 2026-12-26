---
title: "GROUPCALL_SSRC_DUPLICATE_MUCH"
description: "The app needs to retry joining the group call with a new SSRC value."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:GROUPCALL_SSRC_DUPLICATE_MUCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The app needs to retry joining the group call with a new SSRC value.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.joinGroupCall()`](/reference/telegram/functions/phone/join-group-call/)

## Python error class

```python
from miniproto.errors import GroupcallSsrcDuplicateMuch
```

Public access: `miniproto.errors.GroupcallSsrcDuplicateMuch`.

[Schema sources](/reference/telegram/#provenance)
