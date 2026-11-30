---
title: "walletOnchainGiftActionChangePrice"
description: "Telegram type walletOnchainGiftActionChangePrice returning WalletOnchainGiftAction."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "walletOnchainGiftActionChangePrice"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x480a59bd"
---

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

[`WalletOnchainGiftAction`](/reference/telegram/types/results/wallet-onchain-gift-action/)

## Relationships

- Result family: [`WalletOnchainGiftAction`](/reference/telegram/types/results/wallet-onchain-gift-action/)
- Related constructors: [`walletOnchainGiftActionBuy`](/reference/telegram/types/base/wallet-onchain-gift-action-buy/), [`walletOnchainGiftActionDelist`](/reference/telegram/types/base/wallet-onchain-gift-action-delist/), [`walletOnchainGiftActionOfferAccept`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-accept/), [`walletOnchainGiftActionOfferCancel`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-cancel/), [`walletOnchainGiftActionOfferCreate`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-create/), [`walletOnchainGiftActionOfferDecline`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-decline/), [`walletOnchainGiftActionOfferExpire`](/reference/telegram/types/base/wallet-onchain-gift-action-offer-expire/)
- Accepted by: [`walletTransactionPeerOnchainGift`](/reference/telegram/types/base/wallet-transaction-peer-onchain-gift/)

[Schema sources](/reference/telegram/#provenance)
