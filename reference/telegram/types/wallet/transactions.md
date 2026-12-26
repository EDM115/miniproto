# wallet.transactions

Source: https://edm115.github.io/miniproto/reference/telegram/types/wallet/transactions/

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

[`wallet.Transactions`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-transactions.md)

## Relationships

- Result family: [`wallet.Transactions`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-transactions.md)
- Returned by: [`wallet.getTransactions()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-transactions.md), [`wallet.getTransactionsByIDs()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-transactions-by-ids.md), [`wallet.getTransactionsByMsgHash()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-transactions-by-msg-hash.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
