---
title: "wallet.tonConnectChallenge"
description: "Telegram type wallet.tonConnectChallenge returning wallet.TonConnectChallenge."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "wallet.tonConnectChallenge"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4bc89693"
---

## Signature

```tl
wallet.tonConnectChallenge#4bc89693 challenge:bytes event_id:long = wallet.TonConnectChallenge;
```

## Result type

`wallet.TonConnectChallenge`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| challenge | bytes | — | — |  |
| event_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletTonConnectChallenge
```

Public access: `miniproto.raw.types.WalletTonConnectChallenge`.

## Result family

[`wallet.TonConnectChallenge`](/reference/telegram/types/results/wallet-ton-connect-challenge/)

## Relationships

- Result family: [`wallet.TonConnectChallenge`](/reference/telegram/types/results/wallet-ton-connect-challenge/)
- Returned by: [`wallet.tonConnectRegisterKey()`](/reference/telegram/functions/wallet/ton-connect-register-key/)

[Schema sources](/reference/telegram/#provenance)
