---
title: "phoneCallAccepted"
description: "Telegram type phoneCallAccepted returning PhoneCall."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "phoneCallAccepted"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x3660c311"
---

## Signature

```tl
phoneCallAccepted#3660c311 flags:# video:flags.6?true id:long access_hash:long date:int admin_id:long participant_id:long g_b:bytes protocol:PhoneCallProtocol = PhoneCall;
```

## Result type

`PhoneCall`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| video | flags.6?true | flags.6 | — |  |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| date | int | — | — |  |
| admin_id | long | — | — |  |
| participant_id | long | — | — |  |
| g_b | bytes | — | — |  |
| protocol | PhoneCallProtocol | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| video | 6 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PhoneCallAccepted
```

Public access: `miniproto.raw.types.PhoneCallAccepted`.

## Result family

[`PhoneCall`](/reference/telegram/types/results/phone-call/)

## Relationships

- Result family: [`PhoneCall`](/reference/telegram/types/results/phone-call/)
- Related constructors: [`phoneCall`](/reference/telegram/types/base/phone-call/), [`phoneCallDiscarded`](/reference/telegram/types/base/phone-call-discarded/), [`phoneCallEmpty`](/reference/telegram/types/base/phone-call-empty/), [`phoneCallRequested`](/reference/telegram/types/base/phone-call-requested/), [`phoneCallWaiting`](/reference/telegram/types/base/phone-call-waiting/)
- Accepted by: [`phone.phoneCall`](/reference/telegram/types/phone/phone-call/), [`updatePhoneCall`](/reference/telegram/types/base/update-phone-call/)

[Schema sources](/reference/telegram/#provenance)
