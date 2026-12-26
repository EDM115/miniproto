# walletStakingInfo

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-staking-info/

## Signature

```tl
walletStakingInfo#d90a0d4a flags:# halted:flags.0?true deposits_closed:flags.1?true apr:double staked:long available:long pending_ton:long round_closes_at:int daily_profit:flags.2?long monthly_profit:flags.3?long earned_total:flags.4?long = wallet.StakingInfo;
```

## Result type

`wallet.StakingInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| halted | flags.0?true | flags.0 | — |  |
| deposits_closed | flags.1?true | flags.1 | — |  |
| apr | double | — | — |  |
| staked | long | — | — |  |
| available | long | — | — |  |
| pending_ton | long | — | — |  |
| round_closes_at | int | — | — |  |
| daily_profit | flags.2?long | flags.2 | — |  |
| monthly_profit | flags.3?long | flags.3 | — |  |
| earned_total | flags.4?long | flags.4 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| halted | 0 | Controlled by `flags`; present when this bit is set. |
| deposits_closed | 1 | Controlled by `flags`; present when this bit is set. |
| daily_profit | 2 | Controlled by `flags`; present when this bit is set. |
| monthly_profit | 3 | Controlled by `flags`; present when this bit is set. |
| earned_total | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletStakingInfo
```

Public access: `miniproto.raw.types.WalletStakingInfo`.

## Result family

[`wallet.StakingInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-staking-info.md)

## Relationships

- Result family: [`wallet.StakingInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-staking-info.md)
- Returned by: [`wallet.getStakingInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-staking-info.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
