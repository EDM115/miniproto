---
title: "chatOnlines"
description: "Telegram type chatOnlines returning ChatOnlines."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatOnlines"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf041e250"
---

## Signature

```tl
chatOnlines#f041e250 onlines:int = ChatOnlines;
```

## Result type

`ChatOnlines`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| onlines | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatOnlines
```

Public access: `miniproto.raw.types.ChatOnlines`.

## Result family

[`ChatOnlines`](/reference/telegram/types/results/chat-onlines/)

## Relationships

- Result family: [`ChatOnlines`](/reference/telegram/types/results/chat-onlines/)
- Returned by: [`messages.getOnlines()`](/reference/telegram/functions/messages/get-onlines/)

[Schema sources](/reference/telegram/#provenance)
