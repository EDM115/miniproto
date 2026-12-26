# walletStakingPrepared

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-staking-prepared/

## Signature

```tl
walletStakingPrepared#3ea23faf destination:string value:long body:bytes = wallet.StakingPrepared;
```

## Result type

`wallet.StakingPrepared`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| destination | string | — | — |  |
| value | long | — | — |  |
| body | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletStakingPrepared
```

Public access: `miniproto.raw.types.WalletStakingPrepared`.

## Result family

[`wallet.StakingPrepared`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-staking-prepared.md)

## Relationships

- Result family: [`wallet.StakingPrepared`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-staking-prepared.md)
- Returned by: [`wallet.stake()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/stake.md), [`wallet.unstake()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/unstake.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
