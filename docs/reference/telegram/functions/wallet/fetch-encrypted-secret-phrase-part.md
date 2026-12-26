---
title: "wallet.fetchEncryptedSecretPhrasePart"
description: "Telegram function wallet.fetchEncryptedSecretPhrasePart() returning wallet.EncryptedSecretPhrasePart."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "wallet.fetchEncryptedSecretPhrasePart"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf53925cf"
---

## Signature

```tl
wallet.fetchEncryptedSecretPhrasePart#f53925cf token:string public_key:bytes = wallet.EncryptedSecretPhrasePart;
```

## Result type

`wallet.EncryptedSecretPhrasePart`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| token | string | — | — |  |
| public_key | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.functions import WalletFetchEncryptedSecretPhrasePart
```

Public access: `miniproto.raw.functions.WalletFetchEncryptedSecretPhrasePart`.

## Result family

[`wallet.EncryptedSecretPhrasePart`](/reference/telegram/types/results/wallet-encrypted-secret-phrase-part/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`wallet.EncryptedSecretPhrasePart`](/reference/telegram/types/results/wallet-encrypted-secret-phrase-part/)
Known selected constructors: [`wallet.encryptedSecretPhrasePart`](/reference/telegram/types/wallet/encrypted-secret-phrase-part/)

[Schema sources](/reference/telegram/#provenance)
