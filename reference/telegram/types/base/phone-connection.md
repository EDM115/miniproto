# phoneConnection

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/phone-connection/

## Signature

```tl
phoneConnection#9cc123c7 flags:# tcp:flags.0?true id:long ip:string ipv6:string port:int peer_tag:bytes = PhoneConnection;
```

## Result type

`PhoneConnection`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| tcp | flags.0?true | flags.0 | — |  |
| id | long | — | — |  |
| ip | string | — | — |  |
| ipv6 | string | — | — |  |
| port | int | — | — |  |
| peer_tag | bytes | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| tcp | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PhoneConnection
```

Public access: `miniproto.raw.types.PhoneConnection`.

## Result family

[`PhoneConnection`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-connection.md)

## Relationships

- Result family: [`PhoneConnection`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-connection.md)
- Related constructors: [`phoneConnectionWebrtc`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-connection-webrtc.md)
- Accepted by: [`phoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
