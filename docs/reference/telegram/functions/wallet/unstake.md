---
title: "wallet.unstake"
description: "Telegram function wallet.unstake() returning wallet.StakingPrepared."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "wallet.unstake"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf46f432c"
---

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

[`wallet.StakingPrepared`](/reference/telegram/types/results/wallet-staking-prepared/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`wallet.StakingPrepared`](/reference/telegram/types/results/wallet-staking-prepared/)
Known selected constructors: [`walletStakingPrepared`](/reference/telegram/types/base/wallet-staking-prepared/)

## Related methods

[`wallet.stake()`](/reference/telegram/functions/wallet/stake/)

[Schema sources](/reference/telegram/#provenance)
