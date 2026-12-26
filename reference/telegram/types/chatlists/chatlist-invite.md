# chatlists.chatlistInvite

Source: https://edm115.github.io/miniproto/reference/telegram/types/chatlists/chatlist-invite/

## Signature

```tl
chatlists.chatlistInvite#f10ece2f flags:# title_noanimate:flags.1?true title:TextWithEntities emoticon:flags.0?string peers:Vector<Peer> chats:Vector<Chat> users:Vector<User> = chatlists.ChatlistInvite;
```

## Result type

`chatlists.ChatlistInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| title_noanimate | flags.1?true | flags.1 | — |  |
| title | TextWithEntities | — | — |  |
| emoticon | flags.0?string | flags.0 | — |  |
| peers | Vector<Peer> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| title_noanimate | 1 | Controlled by `flags`; present when this bit is set. |
| emoticon | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChatlistsChatlistInvite
```

Public access: `miniproto.raw.types.ChatlistsChatlistInvite`.

## Result family

[`chatlists.ChatlistInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/chatlists-chatlist-invite.md)

## Relationships

- Result family: [`chatlists.ChatlistInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/chatlists-chatlist-invite.md)
- Related constructors: [`chatlists.chatlistInviteAlready`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/chatlist-invite-already.md)
- Returned by: [`chatlists.checkChatlistInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/check-chatlist-invite.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
