---
title: "walletOnchainGiftActionOfferDecline"
description: "Telegram type walletOnchainGiftActionOfferDecline returning WalletOnchainGiftAction."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "walletOnchainGiftActionOfferDecline"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xc5a854ec"
---

## Signature

```tl
walletOnchainGiftActionOfferDecline#c5a854ec flags:# offer_address:string counterparty_address:flags.0?string price:flags.1?long refund_amount:long = WalletOnchainGiftAction;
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

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| counterparty_address | 0 | Controlled by `flags`; present when this bit is set. |
| price | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletOnchainGiftActionOfferDecline
```

Public access: `miniproto.raw.types.WalletOnchainGiftActionOfferDecline`.

## Result family

[`WalletOnchainGiftAction`](/reference/telegram/types/results/wallet-onchain-gift-action/)

## Relationships

- Result family: [`WalletOnchainGiftAction`](/reference/telegram/types/results/wallet-onchain-gift-action/)
- Related constructors: [`walletOnchainGiftActionBuy`](/reference/telegram/types/base/wallet-onchain-gift-action-buy/), [`walletOnchainGiftActionChangePrice`](/reference/telegram/types/base/wallet-onchain-gift-action-change-price/), [`walletOnchainGiftActionDelist`](/reference/telegram/types/base/wallet-onchain-gift-action-delist/), [`walletOnchainGiftActionOfferAccept`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-accept/), [`walletOnchainGiftActionOfferCancel`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-cancel/), [`walletOnchainGiftActionOfferCreate`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-create/), [`walletOnchainGiftActionOfferExpire`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-expire/)
- Accepted by: [`walletTransactionPeerOnchainGift`](/reference/telegram/types/base/wallet-transaction-peer-onchain-gift/)

[Schema sources](/reference/telegram/#provenance)
