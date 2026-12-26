# todoItem

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/todo-item/

## Signature

```tl
todoItem#cba9a52f id:int title:TextWithEntities = TodoItem;
```

## Result type

`TodoItem`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | int | — | — |  |
| title | TextWithEntities | — | — |  |

## Python binding

```python
from miniproto.raw.types import TodoItem
```

Public access: `miniproto.raw.types.TodoItem`.

## Result family

[`TodoItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/todo-item.md)

## Relationships

- Result family: [`TodoItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/todo-item.md)
- Accepted by: [`messages.appendTodoList()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/append-todo-list.md), [`messageActionTodoAppendTasks`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-todo-append-tasks.md), [`todoList`](https://edm115.github.io/miniproto/reference/telegram/types/base/todo-list.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
