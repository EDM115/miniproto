---
title: "phoneConnection"
description: "Telegram type phoneConnection returning PhoneConnection."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "phoneConnection"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x9cc123c7"
---

## Signature

```tl
phoneConnection#9cc123c7 flags:# tcp:flags.0?true id:long ip:string ipv6:string port:int peer_tag:bytes = PhoneConnection;
```

## Result type

`PhoneConnection`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| tcp | flags.0?true | flags.0 | — |  |
| id | long | — | — |  |
| ip | string | — | — |  |
| ipv6 | string | — | — |  |
| port | int | — | — |  |
| peer_tag | bytes | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| tcp | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PhoneConnection
```

Public access: `miniproto.raw.types.PhoneConnection`.

## Result family

[`PhoneConnection`](/reference/telegram/types/results/phone-connection/)

## Relationships

- Result family: [`PhoneConnection`](/reference/telegram/types/results/phone-connection/)
- Related constructors: [`phoneConnectionWebrtc`](/reference/telegram/types/base/phone-connection-webrtc/)
- Accepted by: [`phoneCall`](/reference/telegram/types/base/phone-call/)

[Schema sources](/reference/telegram/#provenance)
