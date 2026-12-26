# phoneCallDiscarded

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-discarded/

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

[`PhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-call.md)

## Relationships

- Result family: [`PhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-call.md)
- Related constructors: [`phoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call.md), [`phoneCallAccepted`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-accepted.md), [`phoneCallEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-empty.md), [`phoneCallRequested`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-requested.md), [`phoneCallWaiting`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-waiting.md)
- Accepted by: [`phone.phoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/phone/phone-call.md), [`updatePhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-phone-call.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
