---
title: "attachMenuBots"
description: "Telegram type attachMenuBots returning AttachMenuBots."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "attachMenuBots"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3c4301c0"
---

## Signature

```tl
attachMenuBots#3c4301c0 hash:long bots:Vector<AttachMenuBot> users:Vector<User> = AttachMenuBots;
```

## Result type

`AttachMenuBots`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| bots | Vector<AttachMenuBot> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AttachMenuBots
```

Public access: `miniproto.raw.types.AttachMenuBots`.

## Result family

[`AttachMenuBots`](/reference/telegram/types/results/attach-menu-bots/)

## Relationships

- Result family: [`AttachMenuBots`](/reference/telegram/types/results/attach-menu-bots/)
- Related constructors: [`attachMenuBotsNotModified`](/reference/telegram/types/base/attach-menu-bots-not-modified/)
- Returned by: [`messages.getAttachMenuBots()`](/reference/telegram/functions/messages/get-attach-menu-bots/)

[Schema sources](/reference/telegram/#provenance)
