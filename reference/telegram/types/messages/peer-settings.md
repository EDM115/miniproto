# messages.peerSettings

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/peer-settings/

## Signature

```tl
messages.peerSettings#6880b94d settings:PeerSettings chats:Vector<Chat> users:Vector<User> = messages.PeerSettings;
```

## Result type

`messages.PeerSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| settings | PeerSettings | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesPeerSettings
```

Public access: `miniproto.raw.types.MessagesPeerSettings`.

## Result family

[`messages.PeerSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-peer-settings.md)

## Relationships

- Result family: [`messages.PeerSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-peer-settings.md)
- Returned by: [`messages.getPeerSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-peer-settings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
