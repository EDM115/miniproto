---
title: "wallet.secretPhraseParts"
description: "Telegram type wallet.secretPhraseParts returning wallet.SecretPhraseParts."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "wallet.secretPhraseParts"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe6d0ef01"
---

## Signature

```tl
wallet.secretPhraseParts#e6d0ef01 token:string dcs:Vector<int> = wallet.SecretPhraseParts;
```

## Result type

`wallet.SecretPhraseParts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| token | string | — | — |  |
| dcs | Vector<int> | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletSecretPhraseParts
```

Public access: `miniproto.raw.types.WalletSecretPhraseParts`.

## Result family

[`wallet.SecretPhraseParts`](/reference/telegram/types/results/wallet-secret-phrase-parts/)

## Relationships

- Result family: [`wallet.SecretPhraseParts`](/reference/telegram/types/results/wallet-secret-phrase-parts/)
- Returned by: [`wallet.exportSecretPhrase()`](/reference/telegram/functions/wallet/export-secret-phrase/)

[Schema sources](/reference/telegram/#provenance)
