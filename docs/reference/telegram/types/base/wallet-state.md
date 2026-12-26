---
title: "walletState"
description: "Telegram type walletState returning WalletState."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "walletState"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x95c5346b"
---

## Signature

```tl
walletState#95c5346b flags:# backup_enabled:flags.0?true can_export_phrase:flags.1?true can_enable_backup:flags.2?true address:string public_key:bytes balance:long = WalletState;
```

## Result type

`WalletState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| backup_enabled | flags.0?true | flags.0 | — |  |
| can_export_phrase | flags.1?true | flags.1 | — |  |
| can_enable_backup | flags.2?true | flags.2 | — |  |
| address | string | — | — |  |
| public_key | bytes | — | — |  |
| balance | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| backup_enabled | 0 | Controlled by `flags`; present when this bit is set. |
| can_export_phrase | 1 | Controlled by `flags`; present when this bit is set. |
| can_enable_backup | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletState
```

Public access: `miniproto.raw.types.WalletState`.

## Result family

[`WalletState`](/reference/telegram/types/results/wallet-state/)

## Relationships

- Result family: [`WalletState`](/reference/telegram/types/results/wallet-state/)
- Related constructors: [`walletStateEmpty`](/reference/telegram/types/base/wallet-state-empty/)
- Accepted by: [`updateWalletState`](/reference/telegram/types/base/update-wallet-state/)
- Returned by: [`wallet.disableBackup()`](/reference/telegram/functions/wallet/disable-backup/), [`wallet.enableBackup()`](/reference/telegram/functions/wallet/enable-backup/), [`wallet.getState()`](/reference/telegram/functions/wallet/get-state/), [`wallet.replaceWallet()`](/reference/telegram/functions/wallet/replace-wallet/)

[Schema sources](/reference/telegram/#provenance)
