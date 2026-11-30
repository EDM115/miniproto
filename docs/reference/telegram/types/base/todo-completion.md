---
title: "todoCompletion"
description: "Telegram type todoCompletion returning TodoCompletion."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "todoCompletion"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x221bb5e4"
---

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

[`TodoCompletion`](/reference/telegram/types/results/todo-completion/)

## Relationships

- Result family: [`TodoCompletion`](/reference/telegram/types/results/todo-completion/)
- Accepted by: [`messageMediaToDo`](/reference/telegram/types/base/message-media-to-do/)

[Schema sources](/reference/telegram/#provenance)
