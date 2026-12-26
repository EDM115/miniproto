---
title: "wallet.enableBackup"
description: "Telegram function wallet.enableBackup() returning WalletState."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "wallet.enableBackup"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4500c525"
---

## Signature

```tl
wallet.enableBackup#4500c525 flags:# parts:Vector<bytes> new_public_key:flags.1?bytes proof:flags.2?WalletOwnershipProof = WalletState;
```

## Result type

`WalletState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| parts | Vector<bytes> | — | — |  |
| new_public_key | flags.1?bytes | flags.1 | — |  |
| proof | flags.2?WalletOwnershipProof | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| new_public_key | 1 | Controlled by `flags`; present when this bit is set. |
| proof | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import WalletEnableBackup
```

Public access: `miniproto.raw.functions.WalletEnableBackup`.

## Result family

[`WalletState`](/reference/telegram/types/results/wallet-state/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`WalletOwnershipProof`](/reference/telegram/types/results/wallet-ownership-proof/)
Known selected constructors: [`walletOwnershipProof`](/reference/telegram/types/base/wallet-ownership-proof/)

## Returned types

[`WalletState`](/reference/telegram/types/results/wallet-state/)
Known selected constructors: [`walletState`](/reference/telegram/types/base/wallet-state/), [`walletStateEmpty`](/reference/telegram/types/base/wallet-state-empty/)

## Related methods

[`wallet.disableBackup()`](/reference/telegram/functions/wallet/disable-backup/), [`wallet.getState()`](/reference/telegram/functions/wallet/get-state/), [`wallet.replaceWallet()`](/reference/telegram/functions/wallet/replace-wallet/)

[Schema sources](/reference/telegram/#provenance)
