---
title: "wallet.stake"
description: "Telegram function wallet.stake() returning wallet.StakingPrepared."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "wallet.stake"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0x321d6b4f"
---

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

[`wallet.StakingPrepared`](/reference/telegram/types/results/wallet-staking-prepared/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`wallet.StakingPrepared`](/reference/telegram/types/results/wallet-staking-prepared/)
Known selected constructors: [`walletStakingPrepared`](/reference/telegram/types/base/wallet-staking-prepared/)

## Related methods

[`wallet.unstake()`](/reference/telegram/functions/wallet/unstake/)

[Schema sources](/reference/telegram/#provenance)
