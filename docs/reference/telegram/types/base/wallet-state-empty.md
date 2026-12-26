---
title: "walletStateEmpty"
description: "Telegram type walletStateEmpty returning WalletState."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "walletStateEmpty"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9cb9b2ec"
---

## Signature

```tl
walletStateEmpty#9cb9b2ec flags:# creating:flags.0?true = WalletState;
```

## Result type

`WalletState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| creating | flags.0?true | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| creating | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletStateEmpty
```

Public access: `miniproto.raw.types.WalletStateEmpty`.

## Result family

[`WalletState`](/reference/telegram/types/results/wallet-state/)

## Relationships

- Result family: [`WalletState`](/reference/telegram/types/results/wallet-state/)
- Related constructors: [`walletState`](/reference/telegram/types/base/wallet-state/)
- Accepted by: [`updateWalletState`](/reference/telegram/types/base/update-wallet-state/)
- Returned by: [`wallet.disableBackup()`](/reference/telegram/functions/wallet/disable-backup/), [`wallet.enableBackup()`](/reference/telegram/functions/wallet/enable-backup/), [`wallet.getState()`](/reference/telegram/functions/wallet/get-state/), [`wallet.replaceWallet()`](/reference/telegram/functions/wallet/replace-wallet/)

[Schema sources](/reference/telegram/#provenance)
