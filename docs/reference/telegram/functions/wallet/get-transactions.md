---
title: "wallet.getTransactions"
description: "Telegram function wallet.getTransactions() returning wallet.Transactions."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "wallet.getTransactions"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa8830a83"
---

## Signature

```tl
wallet.getTransactions#a8830a83 flags:# inbound:flags.0?true outbound:flags.1?true offset:string limit:int = wallet.Transactions;
```

## Result type

`wallet.Transactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| inbound | flags.0?true | flags.0 | — |  |
| outbound | flags.1?true | flags.1 | — |  |
| offset | string | — | — |  |
| limit | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| inbound | 0 | Controlled by `flags`; present when this bit is set. |
| outbound | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import WalletGetTransactions
```

Public access: `miniproto.raw.functions.WalletGetTransactions`.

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

[`wallet.getTransactionsByIDs()`](/reference/telegram/functions/wallet/get-transactions-by-ids/), [`wallet.getTransactionsByMsgHash()`](/reference/telegram/functions/wallet/get-transactions-by-msg-hash/)

[Schema sources](/reference/telegram/#provenance)
