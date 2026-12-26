---
title: "ENTITY_DATE_FORMAT_INVALID"
description: "One of the passed messageEntityFormattedDate objects has an invalid format (i.e. an invalid combination of the format flags)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:ENTITY_DATE_FORMAT_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

One of the passed messageEntityFormattedDate objects has an invalid format (i.e. an invalid combination of the format flags).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/)

## Python error class

```python
from miniproto.errors import EntityDateFormatInvalid
```

Public access: `miniproto.errors.EntityDateFormatInvalid`.

[Schema sources](/reference/telegram/#provenance)
