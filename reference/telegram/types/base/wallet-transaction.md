# walletTransaction

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction/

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

[`WalletTransaction`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-transaction.md)

## Relationships

- Result family: [`WalletTransaction`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-transaction.md)
- Accepted by: [`updateSentWalletTransaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-sent-wallet-transaction.md), [`wallet.transactions`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/transactions.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
