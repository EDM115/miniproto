# chatlists.chatlistUpdates

Source: https://edm115.github.io/miniproto/reference/telegram/types/chatlists/chatlist-updates/

## Signature

```tl
chatlists.chatlistUpdates#93bd878d missing_peers:Vector<Peer> chats:Vector<Chat> users:Vector<User> = chatlists.ChatlistUpdates;
```

## Result type

`chatlists.ChatlistUpdates`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| missing_peers | Vector<Peer> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatlistsChatlistUpdates
```

Public access: `miniproto.raw.types.ChatlistsChatlistUpdates`.

## Result family

[`chatlists.ChatlistUpdates`](https://edm115.github.io/miniproto/reference/telegram/types/results/chatlists-chatlist-updates.md)

## Relationships

- Result family: [`chatlists.ChatlistUpdates`](https://edm115.github.io/miniproto/reference/telegram/types/results/chatlists-chatlist-updates.md)
- Returned by: [`chatlists.getChatlistUpdates()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/get-chatlist-updates.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
