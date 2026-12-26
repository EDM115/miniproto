# walletOnchainGiftActionOfferCreate

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-create/

## Signature

```tl
walletOnchainGiftActionOfferCreate#e50fd20e flags:# offer_address:string counterparty_address:flags.0?string price:long amount:long service_fee:long expires_at:flags.1?int = WalletOnchainGiftAction;
```

## Result type

`WalletOnchainGiftAction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| offer_address | string | — | — |  |
| counterparty_address | flags.0?string | flags.0 | — |  |
| price | long | — | — |  |
| amount | long | — | — |  |
| service_fee | long | — | — |  |
| expires_at | flags.1?int | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| counterparty_address | 0 | Controlled by `flags`; present when this bit is set. |
| expires_at | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletOnchainGiftActionOfferCreate
```

Public access: `miniproto.raw.types.WalletOnchainGiftActionOfferCreate`.

## Result family

[`WalletOnchainGiftAction`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-onchain-gift-action.md)

## Relationships

- Result family: [`WalletOnchainGiftAction`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-onchain-gift-action.md)
- Related constructors: [`walletOnchainGiftActionBuy`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-buy.md), [`walletOnchainGiftActionChangePrice`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-change-price.md), [`walletOnchainGiftActionDelist`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-delist.md), [`walletOnchainGiftActionOfferAccept`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-accept.md), [`walletOnchainGiftActionOfferCancel`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-cancel.md), [`walletOnchainGiftActionOfferDecline`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-decline.md), [`walletOnchainGiftActionOfferExpire`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-expire.md)
- Accepted by: [`walletTransactionPeerOnchainGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-onchain-gift.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
