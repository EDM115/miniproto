---
title: "walletTransactionPeerOnramp"
description: "Telegram type walletTransactionPeerOnramp returning WalletTransactionPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "walletTransactionPeerOnramp"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe595186e"
---

## Signature

```tl
walletTransactionPeerOnramp#e595186e flags:# address:string domain:flags.0?string provider_name:string = WalletTransactionPeer;
```

## Result type

`WalletTransactionPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| address | string | — | — |  |
| domain | flags.0?string | flags.0 | — |  |
| provider_name | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| domain | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletTransactionPeerOnramp
```

Public access: `miniproto.raw.types.WalletTransactionPeerOnramp`.

## Result family

[`WalletTransactionPeer`](/reference/telegram/types/results/wallet-transaction-peer/)

## Relationships

- Result family: [`WalletTransactionPeer`](/reference/telegram/types/results/wallet-transaction-peer/)
- Related constructors: [`walletTransactionPeerAddress`](/reference/telegram/types/base/wallet-transaction-peer-address/), [`walletTransactionPeerChannel`](/reference/telegram/types/base/wallet-transaction-peer-channel/), [`walletTransactionPeerOnchainGift`](/reference/telegram/types/base/wallet-transaction-peer-onchain-gift/), [`walletTransactionPeerStaking`](/reference/telegram/types/base/wallet-transaction-peer-staking/), [`walletTransactionPeerTelegramGift`](/reference/telegram/types/base/wallet-transaction-peer-telegram-gift/), [`walletTransactionPeerUnsupported`](/reference/telegram/types/base/wallet-transaction-peer-unsupported/), [`walletTransactionPeerUser`](/reference/telegram/types/base/wallet-transaction-peer-user/)
- Accepted by: [`walletTransaction`](/reference/telegram/types/base/wallet-transaction/)

[Schema sources](/reference/telegram/#provenance)
