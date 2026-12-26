---
title: "wallet.getTransactionsByMsgHash"
description: "Telegram function wallet.getTransactionsByMsgHash() returning wallet.Transactions."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "wallet.getTransactionsByMsgHash"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa6bb795d"
---

## Signature

```tl
wallet.getTransactionsByMsgHash#a6bb795d msg_hash:Vector<string> = wallet.Transactions;
```

## Result type

`wallet.Transactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| msg_hash | Vector<string> | — | — |  |

## Python binding

```python
from miniproto.raw.functions import WalletGetTransactionsByMsgHash
```

Public access: `miniproto.raw.functions.WalletGetTransactionsByMsgHash`.

## Result family

[`wallet.Transactions`](/reference/telegram/types/results/wallet-transactions/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`wallet.Transactions`](/reference/telegram/types/results/wallet-transactions/)
Known selected constructors: [`wallet.transactions`](/reference/telegram/types/wallet/transactions/)

## Related methods

[`wallet.getTransactions()`](/reference/telegram/functions/wallet/get-transactions/), [`wallet.getTransactionsByIDs()`](/reference/telegram/functions/wallet/get-transactions-by-ids/)

[Schema sources](/reference/telegram/#provenance)
