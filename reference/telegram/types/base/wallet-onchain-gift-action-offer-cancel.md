# walletOnchainGiftActionOfferCancel

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-cancel/

## Signature

```tl
walletOnchainGiftActionOfferCancel#65c8b78d flags:# offer_address:string counterparty_address:flags.0?string price:flags.1?long refund_amount:long fine:flags.2?long = WalletOnchainGiftAction;
```

## Result type

`WalletOnchainGiftAction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| offer_address | string | — | — |  |
| counterparty_address | flags.0?string | flags.0 | — |  |
| price | flags.1?long | flags.1 | — |  |
| refund_amount | long | — | — |  |
| fine | flags.2?long | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| counterparty_address | 0 | Controlled by `flags`; present when this bit is set. |
| price | 1 | Controlled by `flags`; present when this bit is set. |
| fine | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletOnchainGiftActionOfferCancel
```

Public access: `miniproto.raw.types.WalletOnchainGiftActionOfferCancel`.

## Result family

[`WalletOnchainGiftAction`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-onchain-gift-action.md)

## Relationships

- Result family: [`WalletOnchainGiftAction`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-onchain-gift-action.md)
- Related constructors: [`walletOnchainGiftActionBuy`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-buy.md), [`walletOnchainGiftActionChangePrice`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-change-price.md), [`walletOnchainGiftActionDelist`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-delist.md), [`walletOnchainGiftActionOfferAccept`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-accept.md), [`walletOnchainGiftActionOfferCreate`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-create.md), [`walletOnchainGiftActionOfferDecline`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-decline.md), [`walletOnchainGiftActionOfferExpire`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-expire.md)
- Accepted by: [`walletTransactionPeerOnchainGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-onchain-gift.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
