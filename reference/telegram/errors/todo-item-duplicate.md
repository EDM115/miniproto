# TODO_ITEM_DUPLICATE

Source: https://edm115.github.io/miniproto/reference/telegram/errors/todo-item-duplicate/

Duplicate [checklist items](https://core.telegram.org/api/todo) detected.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.appendTodoList()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/append-todo-list.md), [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md)

## Python error class

```python
from miniproto.errors import TodoItemDuplicate
```

Public access: `miniproto.errors.TodoItemDuplicate`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
