---
title: "wallet.tonConnectRegisterKey"
description: "Telegram function wallet.tonConnectRegisterKey() returning wallet.TonConnectChallenge."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "wallet.tonConnectRegisterKey"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0x338bcf1c"
---

## Signature

```tl
wallet.tonConnectRegisterKey#338bcf1c session_id:long client_id:string = wallet.TonConnectChallenge;
```

## Result type

`wallet.TonConnectChallenge`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| session_id | long | — | — |  |
| client_id | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import WalletTonConnectRegisterKey
```

Public access: `miniproto.raw.functions.WalletTonConnectRegisterKey`.

## Result family

[`wallet.TonConnectChallenge`](/reference/telegram/types/results/wallet-ton-connect-challenge/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`wallet.TonConnectChallenge`](/reference/telegram/types/results/wallet-ton-connect-challenge/)
Known selected constructors: [`wallet.tonConnectChallenge`](/reference/telegram/types/wallet/ton-connect-challenge/)

[Schema sources](/reference/telegram/#provenance)
