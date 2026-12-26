---
title: "todoItem"
description: "Telegram type todoItem returning TodoItem."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "todoItem"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xcba9a52f"
---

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

[`TodoItem`](/reference/telegram/types/results/todo-item/)

## Relationships

- Result family: [`TodoItem`](/reference/telegram/types/results/todo-item/)
- Accepted by: [`messages.appendTodoList()`](/reference/telegram/functions/messages/append-todo-list/), [`messageActionTodoAppendTasks`](/reference/telegram/types/base/message-action-todo-append-tasks/), [`todoList`](/reference/telegram/types/base/todo-list/)

[Schema sources](/reference/telegram/#provenance)
