# messages.peerDialogs

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/peer-dialogs/

## Signature

```tl
messages.peerDialogs#a749f3e5 flags:# topics:flags.0?Vector<ForumTopic> dialogs:Vector<Dialog> messages:Vector<Message> chats:Vector<Chat> users:Vector<User> state:updates.State = messages.PeerDialogs;
```

## Result type

`messages.PeerDialogs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| topics | flags.0?Vector<ForumTopic> | flags.0 | — |  |
| dialogs | Vector<Dialog> | — | — |  |
| messages | Vector<Message> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| state | updates.State | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| topics | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesPeerDialogs
```

Public access: `miniproto.raw.types.MessagesPeerDialogs`.

## Result family

[`messages.PeerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-peer-dialogs.md)

## Relationships

- Result family: [`messages.PeerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-peer-dialogs.md)
- Returned by: [`messages.getPeerDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-peer-dialogs.md), [`messages.getPinnedDialogs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-pinned-dialogs.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
