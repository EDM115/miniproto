---
title: "wallet.tonConnectGetPending"
description: "Telegram function wallet.tonConnectGetPending() returning wallet.TonConnectPending."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "wallet.tonConnectGetPending"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0x11aee065"
---

## Signature

```tl
wallet.tonConnectGetPending#11aee065 flags:# dapp_client_id:flags.0?string session_id:flags.1?long = wallet.TonConnectPending;
```

## Result type

`wallet.TonConnectPending`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| dapp_client_id | flags.0?string | flags.0 | — |  |
| session_id | flags.1?long | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| dapp_client_id | 0 | Controlled by `flags`; present when this bit is set. |
| session_id | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import WalletTonConnectGetPending
```

Public access: `miniproto.raw.functions.WalletTonConnectGetPending`.

## Result family

[`wallet.TonConnectPending`](/reference/telegram/types/results/wallet-ton-connect-pending/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`wallet.TonConnectPending`](/reference/telegram/types/results/wallet-ton-connect-pending/)
Known selected constructors: [`wallet.tonConnectPending`](/reference/telegram/types/wallet/ton-connect-pending/)

[Schema sources](/reference/telegram/#provenance)
