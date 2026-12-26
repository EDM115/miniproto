# todoCompletion

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/todo-completion/

## Signature

```tl
todoCompletion#221bb5e4 id:int completed_by:Peer date:int = TodoCompletion;
```

## Result type

`TodoCompletion`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | int | — | — |  |
| completed_by | Peer | — | — |  |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import TodoCompletion
```

Public access: `miniproto.raw.types.TodoCompletion`.

## Result family

[`TodoCompletion`](https://edm115.github.io/miniproto/reference/telegram/types/results/todo-completion.md)

## Relationships

- Result family: [`TodoCompletion`](https://edm115.github.io/miniproto/reference/telegram/types/results/todo-completion.md)
- Accepted by: [`messageMediaToDo`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-to-do.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
