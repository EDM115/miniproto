# tonConnectRequest

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/ton-connect-request/

## Signature

```tl
tonConnectRequest#a15f8513 flags:# session_id:long msg_id:int body:bytes expires:int topic:flags.0?string trace_id:flags.1?string = TonConnectRequest;
```

## Result type

`TonConnectRequest`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| session_id | long | — | — |  |
| msg_id | int | — | — |  |
| body | bytes | — | — |  |
| expires | int | — | — |  |
| topic | flags.0?string | flags.0 | — |  |
| trace_id | flags.1?string | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| topic | 0 | Controlled by `flags`; present when this bit is set. |
| trace_id | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import TonConnectRequest
```

Public access: `miniproto.raw.types.TonConnectRequest`.

## Result family

[`TonConnectRequest`](https://edm115.github.io/miniproto/reference/telegram/types/results/ton-connect-request.md)

## Relationships

- Result family: [`TonConnectRequest`](https://edm115.github.io/miniproto/reference/telegram/types/results/ton-connect-request.md)
- Accepted by: [`wallet.tonConnectPending`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/ton-connect-pending.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
