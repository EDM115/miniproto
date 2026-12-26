---
title: "messages.dhConfig"
description: "Telegram type messages.dhConfig returning messages.DhConfig."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.dhConfig"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2c221edd"
---

## Signature

```tl
messages.dhConfig#2c221edd g:int p:bytes version:int random:bytes = messages.DhConfig;
```

## Result type

`messages.DhConfig`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| g | int | — | — |  |
| p | bytes | — | — |  |
| version | int | — | — |  |
| random | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesDhConfig
```

Public access: `miniproto.raw.types.MessagesDhConfig`.

## Result family

[`messages.DhConfig`](/reference/telegram/types/results/messages-dh-config/)

## Relationships

- Result family: [`messages.DhConfig`](/reference/telegram/types/results/messages-dh-config/)
- Related constructors: [`messages.dhConfigNotModified`](/reference/telegram/types/messages/dh-config-not-modified/)
- Returned by: [`messages.getDhConfig()`](/reference/telegram/functions/messages/get-dh-config/)

[Schema sources](/reference/telegram/#provenance)
