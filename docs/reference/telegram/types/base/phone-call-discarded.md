---
title: "phoneCallDiscarded"
description: "Telegram type phoneCallDiscarded returning PhoneCall."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "phoneCallDiscarded"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x50ca4de1"
---

## Signature

```tl
phoneCallDiscarded#50ca4de1 flags:# need_rating:flags.2?true need_debug:flags.3?true video:flags.6?true id:long reason:flags.0?PhoneCallDiscardReason duration:flags.1?int = PhoneCall;
```

## Result type

`PhoneCall`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| need_rating | flags.2?true | flags.2 | — |  |
| need_debug | flags.3?true | flags.3 | — |  |
| video | flags.6?true | flags.6 | — |  |
| id | long | — | — |  |
| reason | flags.0?PhoneCallDiscardReason | flags.0 | — |  |
| duration | flags.1?int | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| need_rating | 2 | Controlled by `flags`; present when this bit is set. |
| need_debug | 3 | Controlled by `flags`; present when this bit is set. |
| video | 6 | Controlled by `flags`; present when this bit is set. |
| reason | 0 | Controlled by `flags`; present when this bit is set. |
| duration | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PhoneCallDiscarded
```

Public access: `miniproto.raw.types.PhoneCallDiscarded`.

## Result family

[`PhoneCall`](/reference/telegram/types/results/phone-call/)

## Relationships

- Result family: [`PhoneCall`](/reference/telegram/types/results/phone-call/)
- Related constructors: [`phoneCall`](/reference/telegram/types/base/phone-call/), [`phoneCallAccepted`](/reference/telegram/types/base/phone-call-accepted/), [`phoneCallEmpty`](/reference/telegram/types/base/phone-call-empty/), [`phoneCallRequested`](/reference/telegram/types/base/phone-call-requested/), [`phoneCallWaiting`](/reference/telegram/types/base/phone-call-waiting/)
- Accepted by: [`phone.phoneCall`](/reference/telegram/types/phone/phone-call/), [`updatePhoneCall`](/reference/telegram/types/base/update-phone-call/)

[Schema sources](/reference/telegram/#provenance)
