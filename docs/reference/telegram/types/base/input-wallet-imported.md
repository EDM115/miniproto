---
title: "inputWalletImported"
description: "Telegram type inputWalletImported returning InputWalletReplacement."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputWalletImported"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x66a66a3b"
---

## Signature

```tl
inputWalletImported#66a66a3b flags:# public_key:bytes anchor_public_key:flags.0?bytes proof:WalletOwnershipProof = InputWalletReplacement;
```

## Result type

`InputWalletReplacement`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| public_key | bytes | — | — |  |
| anchor_public_key | flags.0?bytes | flags.0 | — |  |
| proof | WalletOwnershipProof | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| anchor_public_key | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputWalletImported
```

Public access: `miniproto.raw.types.InputWalletImported`.

## Result family

[`InputWalletReplacement`](/reference/telegram/types/results/input-wallet-replacement/)

## Relationships

- Result family: [`InputWalletReplacement`](/reference/telegram/types/results/input-wallet-replacement/)
- Related constructors: [`inputWalletNew`](/reference/telegram/types/base/input-wallet-new/)
- Accepted by: [`wallet.replaceWallet()`](/reference/telegram/functions/wallet/replace-wallet/)

[Schema sources](/reference/telegram/#provenance)
