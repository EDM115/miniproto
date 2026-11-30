---
title: "phoneConnectionWebrtc"
description: "Telegram type phoneConnectionWebrtc returning PhoneConnection."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "phoneConnectionWebrtc"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x635fe375"
---

## Signature

```tl
phoneConnectionWebrtc#635fe375 flags:# turn:flags.0?true stun:flags.1?true id:long ip:string ipv6:string port:int username:string password:string = PhoneConnection;
```

## Result type

`PhoneConnection`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| turn | flags.0?true | flags.0 | — |  |
| stun | flags.1?true | flags.1 | — |  |
| id | long | — | — |  |
| ip | string | — | — |  |
| ipv6 | string | — | — |  |
| port | int | — | — |  |
| username | string | — | — |  |
| password | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| turn | 0 | Controlled by `flags`; present when this bit is set. |
| stun | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PhoneConnectionWebrtc
```

Public access: `miniproto.raw.types.PhoneConnectionWebrtc`.

## Result family

[`PhoneConnection`](/reference/telegram/types/results/phone-connection/)

## Relationships

- Result family: [`PhoneConnection`](/reference/telegram/types/results/phone-connection/)
- Related constructors: [`phoneConnection`](/reference/telegram/types/base/phone-connection/)
- Accepted by: [`phoneCall`](/reference/telegram/types/base/phone-call/)

[Schema sources](/reference/telegram/#provenance)
