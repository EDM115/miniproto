---
title: "wallet.transactions"
description: "Telegram type wallet.transactions returning wallet.Transactions."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "wallet.transactions"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4322d5a5"
---

## Signature

```tl
wallet.transactions#4322d5a5 flags:# balance:long transactions:Vector<WalletTransaction> next_offset:flags.0?string chats:Vector<Chat> users:Vector<User> = wallet.Transactions;
```

## Result type

`wallet.Transactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| balance | long | — | — |  |
| transactions | Vector<WalletTransaction> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletTransactions
```

Public access: `miniproto.raw.types.WalletTransactions`.

## Result family

[`wallet.Transactions`](/reference/telegram/types/results/wallet-transactions/)

## Relationships

- Result family: [`wallet.Transactions`](/reference/telegram/types/results/wallet-transactions/)
- Returned by: [`wallet.getTransactions()`](/reference/telegram/functions/wallet/get-transactions/), [`wallet.getTransactionsByIDs()`](/reference/telegram/functions/wallet/get-transactions-by-ids/), [`wallet.getTransactionsByMsgHash()`](/reference/telegram/functions/wallet/get-transactions-by-msg-hash/)

[Schema sources](/reference/telegram/#provenance)
