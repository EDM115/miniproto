# walletTransactionPeerTelegramGift

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-telegram-gift/

## Signature

```tl
walletTransactionPeerTelegramGift#f4729499 flags:# own_profile:flags.0?true = WalletTransactionPeer;
```

## Result type

`WalletTransactionPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| own_profile | flags.0?true | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| own_profile | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletTransactionPeerTelegramGift
```

Public access: `miniproto.raw.types.WalletTransactionPeerTelegramGift`.

## Result family

[`WalletTransactionPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-transaction-peer.md)

## Relationships

- Result family: [`WalletTransactionPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-transaction-peer.md)
- Related constructors: [`walletTransactionPeerAddress`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-address.md), [`walletTransactionPeerChannel`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-channel.md), [`walletTransactionPeerOnchainGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-onchain-gift.md), [`walletTransactionPeerOnramp`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-onramp.md), [`walletTransactionPeerStaking`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-staking.md), [`walletTransactionPeerUnsupported`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-unsupported.md), [`walletTransactionPeerUser`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-user.md)
- Accepted by: [`walletTransaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
