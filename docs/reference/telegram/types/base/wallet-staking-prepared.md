---
title: "walletStakingPrepared"
description: "Telegram type walletStakingPrepared returning wallet.StakingPrepared."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "walletStakingPrepared"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3ea23faf"
---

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

[`wallet.StakingPrepared`](/reference/telegram/types/results/wallet-staking-prepared/)

## Relationships

- Result family: [`wallet.StakingPrepared`](/reference/telegram/types/results/wallet-staking-prepared/)
- Returned by: [`wallet.stake()`](/reference/telegram/functions/wallet/stake/), [`wallet.unstake()`](/reference/telegram/functions/wallet/unstake/)

[Schema sources](/reference/telegram/#provenance)
