---
title: "wallet.tonConnectPending"
description: "Telegram type wallet.tonConnectPending returning wallet.TonConnectPending."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "wallet.tonConnectPending"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0x85c0f124"
---

## Signature

```tl
wallet.tonConnectPending#85c0f124 session:TonConnectSession requests:Vector<TonConnectRequest> = wallet.TonConnectPending;
```

## Result type

`wallet.TonConnectPending`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| session | TonConnectSession | — | — |  |
| requests | Vector<TonConnectRequest> | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletTonConnectPending
```

Public access: `miniproto.raw.types.WalletTonConnectPending`.

## Result family

[`wallet.TonConnectPending`](/reference/telegram/types/results/wallet-ton-connect-pending/)

## Relationships

- Result family: [`wallet.TonConnectPending`](/reference/telegram/types/results/wallet-ton-connect-pending/)
- Returned by: [`wallet.tonConnectGetPending()`](/reference/telegram/functions/wallet/ton-connect-get-pending/)

[Schema sources](/reference/telegram/#provenance)
