# account.connectedBots

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/connected-bots/

## Signature

```tl
account.connectedBots#17d7f87b connected_bots:Vector<ConnectedBot> users:Vector<User> = account.ConnectedBots;
```

## Result type

`account.ConnectedBots`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| connected_bots | Vector<ConnectedBot> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountConnectedBots
```

Public access: `miniproto.raw.types.AccountConnectedBots`.

## Result family

[`account.ConnectedBots`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-connected-bots.md)

## Relationships

- Result family: [`account.ConnectedBots`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-connected-bots.md)
- Returned by: [`account.getConnectedBots()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-connected-bots.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
