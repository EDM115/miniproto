# walletOnchainGiftActionOfferAccept

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-accept/

## Signature

```tl
walletOnchainGiftActionOfferAccept#f4d60e48 flags:# buyer:flags.0?true offer_address:string counterparty_address:string price:long service_fee:long = WalletOnchainGiftAction;
```

## Result type

`WalletOnchainGiftAction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| buyer | flags.0?true | flags.0 | — |  |
| offer_address | string | — | — |  |
| counterparty_address | string | — | — |  |
| price | long | — | — |  |
| service_fee | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| buyer | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletOnchainGiftActionOfferAccept
```

Public access: `miniproto.raw.types.WalletOnchainGiftActionOfferAccept`.

## Result family

[`WalletOnchainGiftAction`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-onchain-gift-action.md)

## Relationships

- Result family: [`WalletOnchainGiftAction`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-onchain-gift-action.md)
- Related constructors: [`walletOnchainGiftActionBuy`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-buy.md), [`walletOnchainGiftActionChangePrice`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-change-price.md), [`walletOnchainGiftActionDelist`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-delist.md), [`walletOnchainGiftActionOfferCancel`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-cancel.md), [`walletOnchainGiftActionOfferCreate`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-create.md), [`walletOnchainGiftActionOfferDecline`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-decline.md), [`walletOnchainGiftActionOfferExpire`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-onchain-gift-action-offer-expire.md)
- Accepted by: [`walletTransactionPeerOnchainGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction-peer-onchain-gift.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
