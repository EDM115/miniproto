---
title: "SCHEDULE_DATE_INVALID"
description: "Invalid schedule date provided."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SCHEDULE_DATE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Invalid schedule date provided.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`phone.createGroupCall()`](/reference/telegram/functions/phone/create-group-call/)

## Python error class

```python
from miniproto.errors import ScheduleDateInvalid
```

Public access: `miniproto.errors.ScheduleDateInvalid`.

[Schema sources](/reference/telegram/#provenance)
