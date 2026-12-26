# wallet.tonConnectSessions

Source: https://edm115.github.io/miniproto/reference/telegram/types/wallet/ton-connect-sessions/

## Signature

```tl
wallet.tonConnectSessions#0e1f6896 sessions:Vector<TonConnectSession> = wallet.TonConnectSessions;
```

## Result type

`wallet.TonConnectSessions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| sessions | Vector<TonConnectSession> | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletTonConnectSessions
```

Public access: `miniproto.raw.types.WalletTonConnectSessions`.

## Result family

[`wallet.TonConnectSessions`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-ton-connect-sessions.md)

## Relationships

- Result family: [`wallet.TonConnectSessions`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-ton-connect-sessions.md)
- Returned by: [`wallet.tonConnectGetSessions()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/ton-connect-get-sessions.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
