# ipPortSecret

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/ip-port-secret/

## Signature

```tl
ipPortSecret#37982646 ipv4:int port:int secret:bytes = IpPort;
```

## Result type

`IpPort`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| ipv4 | int | — | — |  |
| port | int | — | — |  |
| secret | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import IpPortSecret
```

Public access: `miniproto.raw.types.IpPortSecret`.

## Result family

[`IpPort`](https://edm115.github.io/miniproto/reference/telegram/types/results/ip-port.md)

## Relationships

- Result family: [`IpPort`](https://edm115.github.io/miniproto/reference/telegram/types/results/ip-port.md)
- Related constructors: [`ipPort`](https://edm115.github.io/miniproto/reference/telegram/types/base/ip-port.md)
- Accepted by: [`accessPointRule`](https://edm115.github.io/miniproto/reference/telegram/types/base/access-point-rule.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
