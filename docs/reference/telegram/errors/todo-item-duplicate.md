---
title: "TODO_ITEM_DUPLICATE"
description: "Duplicate [checklist items](https://core.telegram.org/api/todo) detected."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TODO_ITEM_DUPLICATE"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Duplicate [checklist items](https://core.telegram.org/api/todo) detected.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.appendTodoList()`](/reference/telegram/functions/messages/append-todo-list/), [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/)

## Python error class

```python
from miniproto.errors import TodoItemDuplicate
```

Public access: `miniproto.errors.TodoItemDuplicate`.

[Schema sources](/reference/telegram/#provenance)
