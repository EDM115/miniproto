---
title: "walletOnchainGiftActionOfferCreate"
description: "Telegram type walletOnchainGiftActionOfferCreate returning WalletOnchainGiftAction."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "walletOnchainGiftActionOfferCreate"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xe50fd20e"
---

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

[`WalletOnchainGiftAction`](/reference/telegram/types/results/wallet-onchain-gift-action/)

## Relationships

- Result family: [`WalletOnchainGiftAction`](/reference/telegram/types/results/wallet-onchain-gift-action/)
- Related constructors: [`walletOnchainGiftActionBuy`](/reference/telegram/types/base/wallet-onchain-gift-action-buy/), [`walletOnchainGiftActionChangePrice`](/reference/telegram/types/base/wallet-onchain-gift-action-change-price/), [`walletOnchainGiftActionDelist`](/reference/telegram/types/base/wallet-onchain-gift-action-delist/), [`walletOnchainGiftActionOfferAccept`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-accept/), [`walletOnchainGiftActionOfferCancel`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-cancel/), [`walletOnchainGiftActionOfferDecline`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-decline/), [`walletOnchainGiftActionOfferExpire`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-expire/)
- Accepted by: [`walletTransactionPeerOnchainGift`](/reference/telegram/types/base/wallet-transaction-peer-onchain-gift/)

[Schema sources](/reference/telegram/#provenance)
