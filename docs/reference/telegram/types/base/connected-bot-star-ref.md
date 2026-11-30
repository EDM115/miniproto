---
title: "connectedBotStarRef"
description: "Telegram type connectedBotStarRef returning ConnectedBotStarRef."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "connectedBotStarRef"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x19a13f71"
---

## Signature

```tl
connectedBotStarRef#19a13f71 flags:# revoked:flags.1?true url:string date:int bot_id:long commission_permille:int duration_months:flags.0?int participants:long revenue:long = ConnectedBotStarRef;
```

## Result type

`ConnectedBotStarRef`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| revoked | flags.1?true | flags.1 | — |  |
| url | string | — | — |  |
| date | int | — | — |  |
| bot_id | long | — | — |  |
| commission_permille | int | — | — |  |
| duration_months | flags.0?int | flags.0 | — |  |
| participants | long | — | — |  |
| revenue | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| revoked | 1 | Controlled by `flags`; present when this bit is set. |
| duration_months | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ConnectedBotStarRef
```

Public access: `miniproto.raw.types.ConnectedBotStarRef`.

## Result family

[`ConnectedBotStarRef`](/reference/telegram/types/results/connected-bot-star-ref/)

## Relationships

- Result family: [`ConnectedBotStarRef`](/reference/telegram/types/results/connected-bot-star-ref/)
- Accepted by: [`payments.connectedStarRefBots`](/reference/telegram/types/payments/connected-star-ref-bots/)

[Schema sources](/reference/telegram/#provenance)
