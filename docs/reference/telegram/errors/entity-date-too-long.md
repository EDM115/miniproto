---
title: "ENTITY_DATE_TOO_LONG"
description: "The maximum text span that can be covered by a date entity is 31 UTF-16 code units if any of the date formatting flags is set, or 127 UTF-16 code units without.  ."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:ENTITY_DATE_TOO_LONG"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The maximum text span that can be covered by a date entity is 31 UTF-16 code units if any of the date formatting flags is set, or 127 UTF-16 code units without.  .

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/)

## Python error class

```python
from miniproto.errors import EntityDateTooLong
```

Public access: `miniproto.errors.EntityDateTooLong`.

[Schema sources](/reference/telegram/#provenance)
