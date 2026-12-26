---
title: "GROUPCALL_NOT_MODIFIED"
description: "Group call settings weren't modified."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:GROUPCALL_NOT_MODIFIED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Group call settings weren't modified.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.toggleGroupCallRecord()`](/reference/telegram/functions/phone/toggle-group-call-record/), [`phone.toggleGroupCallSettings()`](/reference/telegram/functions/phone/toggle-group-call-settings/)

## Python error class

```python
from miniproto.errors import GroupcallNotModified
```

Public access: `miniproto.errors.GroupcallNotModified`.

[Schema sources](/reference/telegram/#provenance)
