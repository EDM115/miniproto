---
title: "todoList"
description: "Telegram type todoList returning TodoList."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "todoList"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x49b92a26"
---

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

[`TodoList`](/reference/telegram/types/results/todo-list/)

## Relationships

- Result family: [`TodoList`](/reference/telegram/types/results/todo-list/)
- Accepted by: [`inputMediaTodo`](/reference/telegram/types/base/input-media-todo/), [`messageMediaToDo`](/reference/telegram/types/base/message-media-to-do/)

[Schema sources](/reference/telegram/#provenance)
