# walletTransactionPeerOnramp

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-onramp/

## Signature

```tl
walletTransactionPeerOnramp#e595186e flags:# address:string domain:flags.0?string provider_name:string = WalletTransactionPeer;
```

## Result type

`WalletTransactionPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| address | string | — | — |  |
| domain | flags.0?string | flags.0 | — |  |
| provider_name | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| domain | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletTransactionPeerOnramp
```

Public access: `miniproto.raw.types.WalletTransactionPeerOnramp`.

## Result family

[`WalletTransactionPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-transaction-peer.md)

## Relationships

- Result family: [`WalletTransactionPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-transaction-peer.md)
- Related constructors: [`walletTransactionPeerAddress`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-address.md), [`walletTransactionPeerChannel`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-channel.md), [`walletTransactionPeerOnchainGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-onchain-gift.md), [`walletTransactionPeerStaking`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-staking.md), [`walletTransactionPeerTelegramGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-telegram-gift.md), [`walletTransactionPeerUnsupported`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-unsupported.md), [`walletTransactionPeerUser`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-user.md)
- Accepted by: [`walletTransaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
