---
title: "wallet.getState"
description: "Telegram function wallet.getState() returning WalletState."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "wallet.getState"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0xab83b33a"
---

## Signature

```tl
wallet.getState#ab83b33a = WalletState;
```

## Result type

`WalletState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import WalletGetState
```

Public access: `miniproto.raw.functions.WalletGetState`.

## Result family

[`WalletState`](/reference/telegram/types/results/wallet-state/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`WalletState`](/reference/telegram/types/results/wallet-state/)
Known selected constructors: [`walletState`](/reference/telegram/types/base/wallet-state/), [`walletStateEmpty`](/reference/telegram/types/base/wallet-state-empty/)

## Related methods

[`wallet.disableBackup()`](/reference/telegram/functions/wallet/disable-backup/), [`wallet.enableBackup()`](/reference/telegram/functions/wallet/enable-backup/), [`wallet.replaceWallet()`](/reference/telegram/functions/wallet/replace-wallet/)

[Schema sources](/reference/telegram/#provenance)
