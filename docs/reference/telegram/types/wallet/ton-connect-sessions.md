---
title: "wallet.tonConnectSessions"
description: "Telegram type wallet.tonConnectSessions returning wallet.TonConnectSessions."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "wallet.tonConnectSessions"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0e1f6896"
---

## Signature

```tl
wallet.tonConnectSessions#0e1f6896 sessions:Vector<TonConnectSession> = wallet.TonConnectSessions;
```

## Result type

`wallet.TonConnectSessions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| sessions | Vector<TonConnectSession> | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletTonConnectSessions
```

Public access: `miniproto.raw.types.WalletTonConnectSessions`.

## Result family

[`wallet.TonConnectSessions`](/reference/telegram/types/results/wallet-ton-connect-sessions/)

## Relationships

- Result family: [`wallet.TonConnectSessions`](/reference/telegram/types/results/wallet-ton-connect-sessions/)
- Returned by: [`wallet.tonConnectGetSessions()`](/reference/telegram/functions/wallet/ton-connect-get-sessions/)

[Schema sources](/reference/telegram/#provenance)
