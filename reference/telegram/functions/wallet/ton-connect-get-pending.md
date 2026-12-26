# wallet.tonConnectGetPending()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/wallet/ton-connect-get-pending/

## Signature

```tl
wallet.tonConnectGetPending#11aee065 flags:# dapp_client_id:flags.0?string session_id:flags.1?long = wallet.TonConnectPending;
```

## Result type

`wallet.TonConnectPending`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| dapp_client_id | flags.0?string | flags.0 | — |  |
| session_id | flags.1?long | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| dapp_client_id | 0 | Controlled by `flags`; present when this bit is set. |
| session_id | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import WalletTonConnectGetPending
```

Public access: `miniproto.raw.functions.WalletTonConnectGetPending`.

## Result family

[`wallet.TonConnectPending`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-ton-connect-pending.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`wallet.TonConnectPending`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-ton-connect-pending.md)
Known selected constructors: [`wallet.tonConnectPending`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/ton-connect-pending.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
