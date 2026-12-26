# wallet.unstake()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/wallet/unstake/

## Signature

```tl
wallet.unstake#f46f432c flags:# withdraw_all:flags.0?true amount:long = wallet.StakingPrepared;
```

## Result type

`wallet.StakingPrepared`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| withdraw_all | flags.0?true | flags.0 | — |  |
| amount | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| withdraw_all | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import WalletUnstake
```

Public access: `miniproto.raw.functions.WalletUnstake`.

## Result family

[`wallet.StakingPrepared`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-staking-prepared.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`wallet.StakingPrepared`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-staking-prepared.md)
Known selected constructors: [`walletStakingPrepared`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-staking-prepared.md)

## Related methods

[`wallet.stake()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/stake.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
