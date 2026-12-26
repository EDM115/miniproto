# phoneCallProtocol

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-protocol/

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

[`PhoneCallProtocol`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-call-protocol.md)

## Relationships

- Result family: [`PhoneCallProtocol`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-call-protocol.md)
- Accepted by: [`phone.acceptCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/accept-call.md), [`phone.confirmCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/confirm-call.md), [`phone.requestCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/request-call.md), [`phoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call.md), [`phoneCallAccepted`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-accepted.md), [`phoneCallRequested`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-requested.md), [`phoneCallWaiting`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-waiting.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
