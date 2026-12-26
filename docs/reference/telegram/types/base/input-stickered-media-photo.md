---
title: "inputStickeredMediaPhoto"
description: "Telegram type inputStickeredMediaPhoto returning InputStickeredMedia."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputStickeredMediaPhoto"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4a992157"
---

## Signature

```tl
inputStickeredMediaPhoto#4a992157 id:InputPhoto = InputStickeredMedia;
```

## Result type

`InputStickeredMedia`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | InputPhoto | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputStickeredMediaPhoto
```

Public access: `miniproto.raw.types.InputStickeredMediaPhoto`.

## Result family

[`InputStickeredMedia`](/reference/telegram/types/results/input-stickered-media/)

## Relationships

- Result family: [`InputStickeredMedia`](/reference/telegram/types/results/input-stickered-media/)
- Related constructors: [`inputStickeredMediaDocument`](/reference/telegram/types/base/input-stickered-media-document/)
- Accepted by: [`messages.getAttachedStickers()`](/reference/telegram/functions/messages/get-attached-stickers/)

[Schema sources](/reference/telegram/#provenance)
