# wallet.tonConnectChallenge

Source: https://edm115.github.io/miniproto/reference/telegram/types/wallet/ton-connect-challenge/

## Signature

```tl
wallet.tonConnectChallenge#4bc89693 challenge:bytes event_id:long = wallet.TonConnectChallenge;
```

## Result type

`wallet.TonConnectChallenge`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| challenge | bytes | — | — |  |
| event_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletTonConnectChallenge
```

Public access: `miniproto.raw.types.WalletTonConnectChallenge`.

## Result family

[`wallet.TonConnectChallenge`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-ton-connect-challenge.md)

## Relationships

- Result family: [`wallet.TonConnectChallenge`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-ton-connect-challenge.md)
- Returned by: [`wallet.tonConnectRegisterKey()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/ton-connect-register-key.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
