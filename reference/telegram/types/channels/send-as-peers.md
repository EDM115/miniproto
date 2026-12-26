# channels.sendAsPeers

Source: https://edm115.github.io/miniproto/reference/telegram/types/channels/send-as-peers/

## Signature

```tl
channels.sendAsPeers#f496b0c6 peers:Vector<SendAsPeer> chats:Vector<Chat> users:Vector<User> = channels.SendAsPeers;
```

## Result type

`channels.SendAsPeers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peers | Vector<SendAsPeer> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChannelsSendAsPeers
```

Public access: `miniproto.raw.types.ChannelsSendAsPeers`.

## Result family

[`channels.SendAsPeers`](https://edm115.github.io/miniproto/reference/telegram/types/results/channels-send-as-peers.md)

## Relationships

- Result family: [`channels.SendAsPeers`](https://edm115.github.io/miniproto/reference/telegram/types/results/channels-send-as-peers.md)
- Returned by: [`channels.getSendAs()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-send-as.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
