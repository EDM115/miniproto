# wallet.getTransactions()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-transactions/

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

[`wallet.Transactions`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-transactions.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`wallet.Transactions`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-transactions.md)
Known selected constructors: [`wallet.transactions`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/transactions.md)

## Related methods

[`wallet.getTransactionsByIDs()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-transactions-by-ids.md), [`wallet.getTransactionsByMsgHash()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-transactions-by-msg-hash.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
