---
title: "wallet.existingBalance"
description: "Telegram type wallet.existingBalance returning wallet.ExistingBalance."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "wallet.existingBalance"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0xbde90a8d"
---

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

[`wallet.ExistingBalance`](/reference/telegram/types/results/wallet-existing-balance/)

## Relationships

- Result family: [`wallet.ExistingBalance`](/reference/telegram/types/results/wallet-existing-balance/)
- Returned by: [`wallet.getExistingWaltBalance()`](/reference/telegram/functions/wallet/get-existing-walt-balance/)

[Schema sources](/reference/telegram/#provenance)
