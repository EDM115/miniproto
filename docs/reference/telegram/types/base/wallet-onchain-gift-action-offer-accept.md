---
title: "walletOnchainGiftActionOfferAccept"
description: "Telegram type walletOnchainGiftActionOfferAccept returning WalletOnchainGiftAction."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "walletOnchainGiftActionOfferAccept"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xf4d60e48"
---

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

[`WalletOnchainGiftAction`](/reference/telegram/types/results/wallet-onchain-gift-action/)

## Relationships

- Result family: [`WalletOnchainGiftAction`](/reference/telegram/types/results/wallet-onchain-gift-action/)
- Related constructors: [`walletOnchainGiftActionBuy`](/reference/telegram/types/base/wallet-onchain-gift-action-buy/), [`walletOnchainGiftActionChangePrice`](/reference/telegram/types/base/wallet-onchain-gift-action-change-price/), [`walletOnchainGiftActionDelist`](/reference/telegram/types/base/wallet-onchain-gift-action-delist/), [`walletOnchainGiftActionOfferCancel`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-cancel/), [`walletOnchainGiftActionOfferCreate`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-create/), [`walletOnchainGiftActionOfferDecline`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-decline/), [`walletOnchainGiftActionOfferExpire`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-expire/)
- Accepted by: [`walletTransactionPeerOnchainGift`](/reference/telegram/types/base/wallet-transaction-peer-onchain-gift/)

[Schema sources](/reference/telegram/#provenance)
