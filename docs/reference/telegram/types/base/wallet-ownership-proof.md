---
title: "walletOwnershipProof"
description: "Telegram type walletOwnershipProof returning WalletOwnershipProof."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "walletOwnershipProof"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x60bccb0d"
---

## Signature

```tl
walletOwnershipProof#60bccb0d timestamp:int signature:bytes = WalletOwnershipProof;
```

## Result type

`WalletOwnershipProof`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| timestamp | int | — | — |  |
| signature | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletOwnershipProof
```

Public access: `miniproto.raw.types.WalletOwnershipProof`.

## Result family

[`WalletOwnershipProof`](/reference/telegram/types/results/wallet-ownership-proof/)

## Relationships

- Result family: [`WalletOwnershipProof`](/reference/telegram/types/results/wallet-ownership-proof/)
- Accepted by: [`wallet.disableBackup()`](/reference/telegram/functions/wallet/disable-backup/), [`wallet.enableBackup()`](/reference/telegram/functions/wallet/enable-backup/), [`inputTonConnectOauthSession`](/reference/telegram/types/base/input-ton-connect-oauth-session/), [`inputWalletImported`](/reference/telegram/types/base/input-wallet-imported/)

[Schema sources](/reference/telegram/#provenance)
