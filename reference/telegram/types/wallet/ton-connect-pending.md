# wallet.tonConnectPending

Source: https://edm115.github.io/miniproto/reference/telegram/types/wallet/ton-connect-pending/

## Signature

```tl
wallet.tonConnectPending#85c0f124 session:TonConnectSession requests:Vector<TonConnectRequest> = wallet.TonConnectPending;
```

## Result type

`wallet.TonConnectPending`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| session | TonConnectSession | — | — |  |
| requests | Vector<TonConnectRequest> | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletTonConnectPending
```

Public access: `miniproto.raw.types.WalletTonConnectPending`.

## Result family

[`wallet.TonConnectPending`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-ton-connect-pending.md)

## Relationships

- Result family: [`wallet.TonConnectPending`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-ton-connect-pending.md)
- Returned by: [`wallet.tonConnectGetPending()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/ton-connect-get-pending.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
