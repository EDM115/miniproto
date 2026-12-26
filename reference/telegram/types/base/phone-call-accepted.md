# phoneCallAccepted

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-accepted/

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

[`PhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-call.md)

## Relationships

- Result family: [`PhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-call.md)
- Related constructors: [`phoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call.md), [`phoneCallDiscarded`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-discarded.md), [`phoneCallEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-empty.md), [`phoneCallRequested`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-requested.md), [`phoneCallWaiting`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-waiting.md)
- Accepted by: [`phone.phoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/phone/phone-call.md), [`updatePhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-phone-call.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
