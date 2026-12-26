# wallet.getTransactionsByIDs()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-transactions-by-ids/

## Signature

```tl
wallet.getTransactionsByIDs#811ceab6 id:Vector<string> = wallet.Transactions;
```

## Result type

`wallet.Transactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | Vector<string> | — | — |  |

## Python binding

```python
from miniproto.raw.functions import WalletGetTransactionsByIDs
```

Public access: `miniproto.raw.functions.WalletGetTransactionsByIDs`.

## Result family

[`wallet.Transactions`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-transactions.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`wallet.Transactions`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-transactions.md)
Known selected constructors: [`wallet.transactions`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/transactions.md)

## Related methods

[`wallet.getTransactions()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-transactions.md), [`wallet.getTransactionsByMsgHash()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-transactions-by-msg-hash.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
