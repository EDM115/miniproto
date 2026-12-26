# TODO_ITEMS_EMPTY

Source: https://edm115.github.io/miniproto/reference/telegram/errors/todo-items-empty/

A checklist was specified, but no [checklist items](https://core.telegram.org/api/todo) were passed.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md)

## Python error class

```python
from miniproto.errors import TodoItemsEmpty
```

Public access: `miniproto.errors.TodoItemsEmpty`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
