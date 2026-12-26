---
title: "wallet.tonConnectCreateSession"
description: "Telegram function wallet.tonConnectCreateSession() returning TonConnectSession."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "wallet.tonConnectCreateSession"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0xcc931046"
---

## Signature

```tl
wallet.tonConnectCreateSession#cc931046 dapp_client_id:string manifest_url:string = TonConnectSession;
```

## Result type

`TonConnectSession`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| dapp_client_id | string | — | — |  |
| manifest_url | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import WalletTonConnectCreateSession
```

Public access: `miniproto.raw.functions.WalletTonConnectCreateSession`.

## Result family

[`TonConnectSession`](/reference/telegram/types/results/ton-connect-session/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`TonConnectSession`](/reference/telegram/types/results/ton-connect-session/)
Known selected constructors: [`tonConnectSession`](/reference/telegram/types/base/ton-connect-session/)

[Schema sources](/reference/telegram/#provenance)
