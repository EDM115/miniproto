---
title: "walletTransactionPeerUser"
description: "Telegram type walletTransactionPeerUser returning WalletTransactionPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "walletTransactionPeerUser"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xd4ea706d"
---

## Signature

```tl
walletTransactionPeerUser#d4ea706d flags:# user_id:long address:string domain:flags.0?string = WalletTransactionPeer;
```

## Result type

`WalletTransactionPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| user_id | long | — | — |  |
| address | string | — | — |  |
| domain | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| domain | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletTransactionPeerUser
```

Public access: `miniproto.raw.types.WalletTransactionPeerUser`.

## Result family

[`WalletTransactionPeer`](/reference/telegram/types/results/wallet-transaction-peer/)

## Relationships

- Result family: [`WalletTransactionPeer`](/reference/telegram/types/results/wallet-transaction-peer/)
- Related constructors: [`walletTransactionPeerAddress`](/reference/telegram/types/base/wallet-transaction-peer-address/), [`walletTransactionPeerChannel`](/reference/telegram/types/base/wallet-transaction-peer-channel/), [`walletTransactionPeerOnchainGift`](/reference/telegram/types/base/wallet-transaction-peer-onchain-gift/), [`walletTransactionPeerOnramp`](/reference/telegram/types/base/wallet-transaction-peer-onramp/), [`walletTransactionPeerStaking`](/reference/telegram/types/base/wallet-transaction-peer-staking/), [`walletTransactionPeerTelegramGift`](/reference/telegram/types/base/wallet-transaction-peer-telegram-gift/), [`walletTransactionPeerUnsupported`](/reference/telegram/types/base/wallet-transaction-peer-unsupported/)
- Accepted by: [`walletTransaction`](/reference/telegram/types/base/wallet-transaction/)

[Schema sources](/reference/telegram/#provenance)
