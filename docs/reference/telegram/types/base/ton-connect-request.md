---
title: "tonConnectRequest"
description: "Telegram type tonConnectRequest returning TonConnectRequest."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "tonConnectRequest"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xa15f8513"
---

## Signature

```tl
tonConnectRequest#a15f8513 flags:# session_id:long msg_id:int body:bytes expires:int topic:flags.0?string trace_id:flags.1?string = TonConnectRequest;
```

## Result type

`TonConnectRequest`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| session_id | long | — | — |  |
| msg_id | int | — | — |  |
| body | bytes | — | — |  |
| expires | int | — | — |  |
| topic | flags.0?string | flags.0 | — |  |
| trace_id | flags.1?string | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| topic | 0 | Controlled by `flags`; present when this bit is set. |
| trace_id | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import TonConnectRequest
```

Public access: `miniproto.raw.types.TonConnectRequest`.

## Result family

[`TonConnectRequest`](/reference/telegram/types/results/ton-connect-request/)

## Relationships

- Result family: [`TonConnectRequest`](/reference/telegram/types/results/ton-connect-request/)
- Accepted by: [`wallet.tonConnectPending`](/reference/telegram/types/wallet/ton-connect-pending/)

[Schema sources](/reference/telegram/#provenance)
