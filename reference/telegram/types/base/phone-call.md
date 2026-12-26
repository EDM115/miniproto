# phoneCall

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call/

## Signature

```tl
phoneCall#30535af5 flags:# p2p_allowed:flags.5?true video:flags.6?true conference_supported:flags.8?true id:long access_hash:long date:int admin_id:long participant_id:long g_a_or_b:bytes key_fingerprint:long protocol:PhoneCallProtocol connections:Vector<PhoneConnection> start_date:int custom_parameters:flags.7?DataJSON = PhoneCall;
```

## Result type

`PhoneCall`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| p2p_allowed | flags.5?true | flags.5 | — |  |
| video | flags.6?true | flags.6 | — |  |
| conference_supported | flags.8?true | flags.8 | — |  |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| date | int | — | — |  |
| admin_id | long | — | — |  |
| participant_id | long | — | — |  |
| g_a_or_b | bytes | — | — |  |
| key_fingerprint | long | — | — |  |
| protocol | PhoneCallProtocol | — | — |  |
| connections | Vector<PhoneConnection> | — | — |  |
| start_date | int | — | — |  |
| custom_parameters | flags.7?DataJSON | flags.7 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| p2p_allowed | 5 | Controlled by `flags`; present when this bit is set. |
| video | 6 | Controlled by `flags`; present when this bit is set. |
| conference_supported | 8 | Controlled by `flags`; present when this bit is set. |
| custom_parameters | 7 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PhoneCall
```

Public access: `miniproto.raw.types.PhoneCall`.

## Result family

[`PhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-call.md)

## Relationships

- Result family: [`PhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-call.md)
- Related constructors: [`phoneCallAccepted`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-accepted.md), [`phoneCallDiscarded`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-discarded.md), [`phoneCallEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-empty.md), [`phoneCallRequested`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-requested.md), [`phoneCallWaiting`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-waiting.md)
- Accepted by: [`phone.phoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/phone/phone-call.md), [`updatePhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-phone-call.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
