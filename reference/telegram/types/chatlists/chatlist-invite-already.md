# chatlists.chatlistInviteAlready

Source: https://edm115.github.io/miniproto/reference/telegram/types/chatlists/chatlist-invite-already/

## Signature

```tl
chatlists.chatlistInviteAlready#fa87f659 filter_id:int missing_peers:Vector<Peer> already_peers:Vector<Peer> chats:Vector<Chat> users:Vector<User> = chatlists.ChatlistInvite;
```

## Result type

`chatlists.ChatlistInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| filter_id | int | — | — |  |
| missing_peers | Vector<Peer> | — | — |  |
| already_peers | Vector<Peer> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatlistsChatlistInviteAlready
```

Public access: `miniproto.raw.types.ChatlistsChatlistInviteAlready`.

## Result family

[`chatlists.ChatlistInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/chatlists-chatlist-invite.md)

## Relationships

- Result family: [`chatlists.ChatlistInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/chatlists-chatlist-invite.md)
- Related constructors: [`chatlists.chatlistInvite`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/chatlist-invite.md)
- Returned by: [`chatlists.checkChatlistInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/check-chatlist-invite.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
