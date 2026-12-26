---
title: "walletTransactionPeerOnchainGift"
description: "Telegram type walletTransactionPeerOnchainGift returning WalletTransactionPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "walletTransactionPeerOnchainGift"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4af4aff8"
---

## Signature

```tl
walletTransactionPeerOnchainGift#4af4aff8 action:WalletOnchainGiftAction = WalletTransactionPeer;
```

## Result type

`WalletTransactionPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| action | WalletOnchainGiftAction | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletTransactionPeerOnchainGift
```

Public access: `miniproto.raw.types.WalletTransactionPeerOnchainGift`.

## Result family

[`WalletTransactionPeer`](/reference/telegram/types/results/wallet-transaction-peer/)

## Relationships

- Result family: [`WalletTransactionPeer`](/reference/telegram/types/results/wallet-transaction-peer/)
- Related constructors: [`walletTransactionPeerAddress`](/reference/telegram/types/base/wallet-transaction-peer-address/), [`walletTransactionPeerChannel`](/reference/telegram/types/base/wallet-transaction-peer-channel/), [`walletTransactionPeerOnramp`](/reference/telegram/types/base/wallet-transaction-peer-onramp/), [`walletTransactionPeerStaking`](/reference/telegram/types/base/wallet-transaction-peer-staking/), [`walletTransactionPeerTelegramGift`](/reference/telegram/types/base/wallet-transaction-peer-telegram-gift/), [`walletTransactionPeerUnsupported`](/reference/telegram/types/base/wallet-transaction-peer-unsupported/), [`walletTransactionPeerUser`](/reference/telegram/types/base/wallet-transaction-peer-user/)
- Accepted by: [`walletTransaction`](/reference/telegram/types/base/wallet-transaction/)

[Schema sources](/reference/telegram/#provenance)
