---
title: "wallet.holderDc"
description: "Telegram type wallet.holderDc returning wallet.HolderDc."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "wallet.holderDc"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf9d612ef"
---

## Signature

```tl
wallet.holderDc#f9d612ef dc:int public_key:bytes = wallet.HolderDc;
```

## Result type

`wallet.HolderDc`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| dc | int | — | — |  |
| public_key | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletHolderDc
```

Public access: `miniproto.raw.types.WalletHolderDc`.

## Result family

[`wallet.HolderDc`](/reference/telegram/types/results/wallet-holder-dc/)

## Relationships

- Result family: [`wallet.HolderDc`](/reference/telegram/types/results/wallet-holder-dc/)
- Returned by: [`wallet.getBackupHolderDcs()`](/reference/telegram/functions/wallet/get-backup-holder-dcs/)

[Schema sources](/reference/telegram/#provenance)
