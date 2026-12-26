---
title: "ENTITY_DATE_INVALID"
description: "One of the passed messageEntityFormattedDate objects has an invalid date: the allowed value ranges from `0` to the current date plus 1098 days (`time()+1098*86400`)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:ENTITY_DATE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

One of the passed messageEntityFormattedDate objects has an invalid date: the allowed value ranges from `0` to the current date plus 1098 days (`time()+1098*86400`).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/)

## Python error class

```python
from miniproto.errors import EntityDateInvalid
```

Public access: `miniproto.errors.EntityDateInvalid`.

[Schema sources](/reference/telegram/#provenance)
