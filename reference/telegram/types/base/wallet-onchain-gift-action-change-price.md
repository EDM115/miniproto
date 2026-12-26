# walletOnchainGiftActionChangePrice

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-change-price/

## Signature

```tl
walletOnchainGiftActionChangePrice#480a59bd flags:# old_price:flags.0?long new_price:long = WalletOnchainGiftAction;
```

## Result type

`WalletOnchainGiftAction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| old_price | flags.0?long | flags.0 | — |  |
| new_price | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| old_price | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletOnchainGiftActionChangePrice
```

Public access: `miniproto.raw.types.WalletOnchainGiftActionChangePrice`.

## Result family

[`WalletOnchainGiftAction`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-onchain-gift-action.md)

## Relationships

- Result family: [`WalletOnchainGiftAction`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-onchain-gift-action.md)
- Related constructors: [`walletOnchainGiftActionBuy`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-buy.md), [`walletOnchainGiftActionDelist`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-delist.md), [`walletOnchainGiftActionOfferAccept`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-accept.md), [`walletOnchainGiftActionOfferCancel`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-cancel.md), [`walletOnchainGiftActionOfferCreate`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-create.md), [`walletOnchainGiftActionOfferDecline`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-decline.md), [`walletOnchainGiftActionOfferExpire`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-expire.md)
- Accepted by: [`walletTransactionPeerOnchainGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-onchain-gift.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
