# wallet.tonConnectRegisterKey()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/wallet/ton-connect-register-key/

## Signature

```tl
wallet.tonConnectRegisterKey#338bcf1c session_id:long client_id:string = wallet.TonConnectChallenge;
```

## Result type

`wallet.TonConnectChallenge`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| session_id | long | — | — |  |
| client_id | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import WalletTonConnectRegisterKey
```

Public access: `miniproto.raw.functions.WalletTonConnectRegisterKey`.

## Result family

[`wallet.TonConnectChallenge`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-ton-connect-challenge.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`wallet.TonConnectChallenge`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-ton-connect-challenge.md)
Known selected constructors: [`wallet.tonConnectChallenge`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/ton-connect-challenge.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
