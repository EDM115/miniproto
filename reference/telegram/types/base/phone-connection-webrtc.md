# phoneConnectionWebrtc

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/phone-connection-webrtc/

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

[`PhoneConnection`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-connection.md)

## Relationships

- Result family: [`PhoneConnection`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-connection.md)
- Related constructors: [`phoneConnection`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-connection.md)
- Accepted by: [`phoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
