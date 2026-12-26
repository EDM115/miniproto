# sendAsPeer

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/send-as-peer/

## Signature

```tl
sendAsPeer#b81c7034 flags:# premium_required:flags.0?true peer:Peer = SendAsPeer;
```

## Result type

`SendAsPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| premium_required | flags.0?true | flags.0 | — |  |
| peer | Peer | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| premium_required | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SendAsPeer
```

Public access: `miniproto.raw.types.SendAsPeer`.

## Result family

[`SendAsPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/send-as-peer.md)

## Relationships

- Result family: [`SendAsPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/send-as-peer.md)
- Accepted by: [`channels.sendAsPeers`](https://edm115.github.io/miniproto/reference/telegram/types/channels/send-as-peers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
