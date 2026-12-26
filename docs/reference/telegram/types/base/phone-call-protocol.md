---
title: "phoneCallProtocol"
description: "Telegram type phoneCallProtocol returning PhoneCallProtocol."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "phoneCallProtocol"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xfc878fc8"
---

## Signature

```tl
phoneCallProtocol#fc878fc8 flags:# udp_p2p:flags.0?true udp_reflector:flags.1?true min_layer:int max_layer:int library_versions:Vector<string> = PhoneCallProtocol;
```

## Result type

`PhoneCallProtocol`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| udp_p2p | flags.0?true | flags.0 | — |  |
| udp_reflector | flags.1?true | flags.1 | — |  |
| min_layer | int | — | — |  |
| max_layer | int | — | — |  |
| library_versions | Vector<string> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| udp_p2p | 0 | Controlled by `flags`; present when this bit is set. |
| udp_reflector | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PhoneCallProtocol
```

Public access: `miniproto.raw.types.PhoneCallProtocol`.

## Result family

[`PhoneCallProtocol`](/reference/telegram/types/results/phone-call-protocol/)

## Relationships

- Result family: [`PhoneCallProtocol`](/reference/telegram/types/results/phone-call-protocol/)
- Accepted by: [`phone.acceptCall()`](/reference/telegram/functions/phone/accept-call/), [`phone.confirmCall()`](/reference/telegram/functions/phone/confirm-call/), [`phone.requestCall()`](/reference/telegram/functions/phone/request-call/), [`phoneCall`](/reference/telegram/types/base/phone-call/), [`phoneCallAccepted`](/reference/telegram/types/base/phone-call-accepted/), [`phoneCallRequested`](/reference/telegram/types/base/phone-call-requested/), [`phoneCallWaiting`](/reference/telegram/types/base/phone-call-waiting/)

[Schema sources](/reference/telegram/#provenance)
