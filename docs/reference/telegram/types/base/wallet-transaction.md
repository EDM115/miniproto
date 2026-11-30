---
title: "walletTransaction"
description: "Telegram type walletTransaction returning WalletTransaction."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "walletTransaction"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x952dc143"
---

## Signature

```tl
walletTransaction#952dc143 flags:# incoming:flags.0?true gasless:flags.1?true failed:flags.2?true key_change:flags.5?true comment_encrypted:flags.6?true suspected_spam:flags.8?true id:string amount:long fee:long date:int peer:WalletTransactionPeer comment:flags.3?string tx_hash:flags.4?string nft:flags.7?wallet.NftItem = WalletTransaction;
```

## Result type

`WalletTransaction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| incoming | flags.0?true | flags.0 | — |  |
| gasless | flags.1?true | flags.1 | — |  |
| failed | flags.2?true | flags.2 | — |  |
| key_change | flags.5?true | flags.5 | — |  |
| comment_encrypted | flags.6?true | flags.6 | — |  |
| suspected_spam | flags.8?true | flags.8 | — |  |
| id | string | — | — |  |
| amount | long | — | — |  |
| fee | long | — | — |  |
| date | int | — | — |  |
| peer | WalletTransactionPeer | — | — |  |
| comment | flags.3?string | flags.3 | — |  |
| tx_hash | flags.4?string | flags.4 | — |  |
| nft | flags.7?wallet.NftItem | flags.7 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| incoming | 0 | Controlled by `flags`; present when this bit is set. |
| gasless | 1 | Controlled by `flags`; present when this bit is set. |
| failed | 2 | Controlled by `flags`; present when this bit is set. |
| key_change | 5 | Controlled by `flags`; present when this bit is set. |
| comment_encrypted | 6 | Controlled by `flags`; present when this bit is set. |
| suspected_spam | 8 | Controlled by `flags`; present when this bit is set. |
| comment | 3 | Controlled by `flags`; present when this bit is set. |
| tx_hash | 4 | Controlled by `flags`; present when this bit is set. |
| nft | 7 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletTransaction
```

Public access: `miniproto.raw.types.WalletTransaction`.

## Result family

[`WalletTransaction`](/reference/telegram/types/results/wallet-transaction/)

## Relationships

- Result family: [`WalletTransaction`](/reference/telegram/types/results/wallet-transaction/)
- Accepted by: [`updateSentWalletTransaction`](/reference/telegram/types/base/update-sent-wallet-transaction/), [`wallet.transactions`](/reference/telegram/types/wallet/transactions/)

[Schema sources](/reference/telegram/#provenance)
