# todoList

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/todo-list/

## Signature

```tl
todoList#49b92a26 flags:# others_can_append:flags.0?true others_can_complete:flags.1?true title:TextWithEntities list:Vector<TodoItem> = TodoList;
```

## Result type

`TodoList`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| others_can_append | flags.0?true | flags.0 | — |  |
| others_can_complete | flags.1?true | flags.1 | — |  |
| title | TextWithEntities | — | — |  |
| list | Vector<TodoItem> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| others_can_append | 0 | Controlled by `flags`; present when this bit is set. |
| others_can_complete | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import TodoList
```

Public access: `miniproto.raw.types.TodoList`.

## Result family

[`TodoList`](https://edm115.github.io/miniproto/reference/telegram/types/results/todo-list.md)

## Relationships

- Result family: [`TodoList`](https://edm115.github.io/miniproto/reference/telegram/types/results/todo-list.md)
- Accepted by: [`inputMediaTodo`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-todo.md), [`messageMediaToDo`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-to-do.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
