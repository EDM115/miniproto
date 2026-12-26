# payments.connectedStarRefBots

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/connected-star-ref-bots/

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

[`payments.ConnectedStarRefBots`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-connected-star-ref-bots.md)

## Relationships

- Result family: [`payments.ConnectedStarRefBots`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-connected-star-ref-bots.md)
- Returned by: [`payments.connectStarRefBot()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/connect-star-ref-bot.md), [`payments.editConnectedStarRefBot()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/edit-connected-star-ref-bot.md), [`payments.getConnectedStarRefBot()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-connected-star-ref-bot.md), [`payments.getConnectedStarRefBots()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-connected-star-ref-bots.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
