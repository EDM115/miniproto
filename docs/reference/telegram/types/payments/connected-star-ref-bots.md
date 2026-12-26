---
title: "payments.connectedStarRefBots"
description: "Telegram type payments.connectedStarRefBots returning payments.ConnectedStarRefBots."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.connectedStarRefBots"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x98d5ea1d"
---

## Signature

```tl
payments.connectedStarRefBots#98d5ea1d count:int connected_bots:Vector<ConnectedBotStarRef> users:Vector<User> = payments.ConnectedStarRefBots;
```

## Result type

`payments.ConnectedStarRefBots`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| connected_bots | Vector<ConnectedBotStarRef> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsConnectedStarRefBots
```

Public access: `miniproto.raw.types.PaymentsConnectedStarRefBots`.

## Result family

[`payments.ConnectedStarRefBots`](/reference/telegram/types/results/payments-connected-star-ref-bots/)

## Relationships

- Result family: [`payments.ConnectedStarRefBots`](/reference/telegram/types/results/payments-connected-star-ref-bots/)
- Returned by: [`payments.connectStarRefBot()`](/reference/telegram/functions/payments/connect-star-ref-bot/), [`payments.editConnectedStarRefBot()`](/reference/telegram/functions/payments/edit-connected-star-ref-bot/), [`payments.getConnectedStarRefBot()`](/reference/telegram/functions/payments/get-connected-star-ref-bot/), [`payments.getConnectedStarRefBots()`](/reference/telegram/functions/payments/get-connected-star-ref-bots/)

[Schema sources](/reference/telegram/#provenance)
