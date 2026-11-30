---
title: "botVerification"
description: "Telegram type botVerification returning BotVerification."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "botVerification"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xf72e0ed9"
---

## Signature

```tl
botVerification#f72e0ed9 bot_id:long icon:long description:TextWithEntities = BotVerification;
```

## Result type

`BotVerification`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| bot_id | long | — | — |  |
| icon | long | — | — |  |
| description | TextWithEntities | — | — |  |

## Python binding

```python
from miniproto.raw.types import BotVerification
```

Public access: `miniproto.raw.types.BotVerification`.

## Result family

[`BotVerification`](/reference/telegram/types/results/bot-verification/)

## Relationships

- Result family: [`BotVerification`](/reference/telegram/types/results/bot-verification/)
- Accepted by: [`channelFull`](/reference/telegram/types/base/channel-full/), [`chatInvite`](/reference/telegram/types/base/chat-invite/), [`userFull`](/reference/telegram/types/base/user-full/)

[Schema sources](/reference/telegram/#provenance)
