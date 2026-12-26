# phoneCallWaiting

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-waiting/

## Signature

```tl
phoneCallWaiting#c5226f17 flags:# video:flags.6?true id:long access_hash:long date:int admin_id:long participant_id:long protocol:PhoneCallProtocol receive_date:flags.0?int = PhoneCall;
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
| protocol | PhoneCallProtocol | — | — |  |
| receive_date | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| video | 6 | Controlled by `flags`; present when this bit is set. |
| receive_date | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PhoneCallWaiting
```

Public access: `miniproto.raw.types.PhoneCallWaiting`.

## Result family

[`PhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-call.md)

## Relationships

- Result family: [`PhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-call.md)
- Related constructors: [`phoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call.md), [`phoneCallAccepted`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-accepted.md), [`phoneCallDiscarded`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-discarded.md), [`phoneCallEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-empty.md), [`phoneCallRequested`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-requested.md)
- Accepted by: [`phone.phoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/phone/phone-call.md), [`updatePhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-phone-call.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
