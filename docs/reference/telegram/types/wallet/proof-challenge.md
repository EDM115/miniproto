---
title: "wallet.proofChallenge"
description: "Telegram type wallet.proofChallenge returning wallet.ProofChallenge."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "wallet.proofChallenge"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0x99e41707"
---

## Signature

```tl
wallet.proofChallenge#99e41707 payload:string expires:int domain:string = wallet.ProofChallenge;
```

## Result type

`wallet.ProofChallenge`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| payload | string | — | — |  |
| expires | int | — | — |  |
| domain | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletProofChallenge
```

Public access: `miniproto.raw.types.WalletProofChallenge`.

## Result family

[`wallet.ProofChallenge`](/reference/telegram/types/results/wallet-proof-challenge/)

## Relationships

- Result family: [`wallet.ProofChallenge`](/reference/telegram/types/results/wallet-proof-challenge/)
- Returned by: [`wallet.getProofChallenge()`](/reference/telegram/functions/wallet/get-proof-challenge/)

[Schema sources](/reference/telegram/#provenance)
