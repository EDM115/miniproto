---
title: "connectedBot"
description: "Telegram type connectedBot returning ConnectedBot."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "connectedBot"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x033ed001"
---

## Signature

```tl
connectedBot#033ed001 flags:# bot_id:long recipients:BusinessBotRecipients rights:BusinessBotRights device:flags.0?string date:flags.1?int location:flags.2?string = ConnectedBot;
```

## Result type

`ConnectedBot`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| bot_id | long | — | — |  |
| recipients | BusinessBotRecipients | — | — |  |
| rights | BusinessBotRights | — | — |  |
| device | flags.0?string | flags.0 | — |  |
| date | flags.1?int | flags.1 | — |  |
| location | flags.2?string | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| device | 0 | Controlled by `flags`; present when this bit is set. |
| date | 1 | Controlled by `flags`; present when this bit is set. |
| location | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ConnectedBot
```

Public access: `miniproto.raw.types.ConnectedBot`.

## Result family

[`ConnectedBot`](/reference/telegram/types/results/connected-bot/)

## Relationships

- Result family: [`ConnectedBot`](/reference/telegram/types/results/connected-bot/)
- Accepted by: [`account.connectedBots`](/reference/telegram/types/account/connected-bots/)

[Schema sources](/reference/telegram/#provenance)
