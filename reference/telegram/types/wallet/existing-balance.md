# wallet.existingBalance

Source: https://edm115.github.io/miniproto/reference/telegram/types/wallet/existing-balance/

## Signature

```tl
wallet.existingBalance#bde90a8d flags:# has_balance:flags.0?true url:string = wallet.ExistingBalance;
```

## Result type

`wallet.ExistingBalance`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| has_balance | flags.0?true | flags.0 | — |  |
| url | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| has_balance | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletExistingBalance
```

Public access: `miniproto.raw.types.WalletExistingBalance`.

## Result family

[`wallet.ExistingBalance`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-existing-balance.md)

## Relationships

- Result family: [`wallet.ExistingBalance`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-existing-balance.md)
- Returned by: [`wallet.getExistingWaltBalance()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-existing-walt-balance.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
