---
title: "walletTransactionPeerAddress"
description: "Telegram type walletTransactionPeerAddress returning WalletTransactionPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "walletTransactionPeerAddress"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x062cc1bc"
---

## Signature

```tl
walletTransactionPeerAddress#062cc1bc flags:# address:string domain:flags.0?string = WalletTransactionPeer;
```

## Result type

`WalletTransactionPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| address | string | — | — |  |
| domain | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| domain | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletTransactionPeerAddress
```

Public access: `miniproto.raw.types.WalletTransactionPeerAddress`.

## Result family

[`WalletTransactionPeer`](/reference/telegram/types/results/wallet-transaction-peer/)

## Relationships

- Result family: [`WalletTransactionPeer`](/reference/telegram/types/results/wallet-transaction-peer/)
- Related constructors: [`walletTransactionPeerChannel`](/reference/telegram/types/base/wallet-transaction-peer-channel/), [`walletTransactionPeerOnchainGift`](/reference/telegram/types/base/wallet-transaction-peer-onchain-gift/), [`walletTransactionPeerOnramp`](/reference/telegram/types/base/wallet-transaction-peer-onramp/), [`walletTransactionPeerStaking`](/reference/telegram/types/base/wallet-transaction-peer-staking/), [`walletTransactionPeerTelegramGift`](/reference/telegram/types/base/wallet-transaction-peer-telegram-gift/), [`walletTransactionPeerUnsupported`](/reference/telegram/types/base/wallet-transaction-peer-unsupported/), [`walletTransactionPeerUser`](/reference/telegram/types/base/wallet-transaction-peer-user/)
- Accepted by: [`walletTransaction`](/reference/telegram/types/base/wallet-transaction/)

[Schema sources](/reference/telegram/#provenance)
