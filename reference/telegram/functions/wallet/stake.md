# wallet.stake()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/wallet/stake/

## Signature

```tl
wallet.stake#321d6b4f flags:# stake_all:flags.0?true amount:long = wallet.StakingPrepared;
```

## Result type

`wallet.StakingPrepared`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| stake_all | flags.0?true | flags.0 | — |  |
| amount | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| stake_all | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import WalletStake
```

Public access: `miniproto.raw.functions.WalletStake`.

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

[`wallet.unstake()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/unstake.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
