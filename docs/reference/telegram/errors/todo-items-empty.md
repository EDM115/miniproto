---
title: "TODO_ITEMS_EMPTY"
description: "A checklist was specified, but no [checklist items](https://core.telegram.org/api/todo) were passed."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TODO_ITEMS_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A checklist was specified, but no [checklist items](https://core.telegram.org/api/todo) were passed.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/)

## Python error class

```python
from miniproto.errors import TodoItemsEmpty
```

Public access: `miniproto.errors.TodoItemsEmpty`.

[Schema sources](/reference/telegram/#provenance)
