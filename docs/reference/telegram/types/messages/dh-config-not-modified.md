---
title: "messages.dhConfigNotModified"
description: "Telegram type messages.dhConfigNotModified returning messages.DhConfig."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.dhConfigNotModified"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc0e24635"
---

## Signature

```tl
messages.dhConfigNotModified#c0e24635 random:bytes = messages.DhConfig;
```

## Result type

`messages.DhConfig`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| random | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesDhConfigNotModified
```

Public access: `miniproto.raw.types.MessagesDhConfigNotModified`.

## Result family

[`messages.DhConfig`](/reference/telegram/types/results/messages-dh-config/)

## Relationships

- Result family: [`messages.DhConfig`](/reference/telegram/types/results/messages-dh-config/)
- Related constructors: [`messages.dhConfig`](/reference/telegram/types/messages/dh-config/)
- Returned by: [`messages.getDhConfig()`](/reference/telegram/functions/messages/get-dh-config/)

[Schema sources](/reference/telegram/#provenance)
