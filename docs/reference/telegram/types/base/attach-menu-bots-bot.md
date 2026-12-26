---
title: "attachMenuBotsBot"
description: "Telegram type attachMenuBotsBot returning AttachMenuBotsBot."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "attachMenuBotsBot"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x93bf667f"
---

## Signature

```tl
attachMenuBotsBot#93bf667f bot:AttachMenuBot users:Vector<User> = AttachMenuBotsBot;
```

## Result type

`AttachMenuBotsBot`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| bot | AttachMenuBot | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AttachMenuBotsBot
```

Public access: `miniproto.raw.types.AttachMenuBotsBot`.

## Result family

[`AttachMenuBotsBot`](/reference/telegram/types/results/attach-menu-bots-bot/)

## Relationships

- Result family: [`AttachMenuBotsBot`](/reference/telegram/types/results/attach-menu-bots-bot/)
- Returned by: [`messages.getAttachMenuBot()`](/reference/telegram/functions/messages/get-attach-menu-bot/)

[Schema sources](/reference/telegram/#provenance)
