# chatInvitePeek

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite-peek/

## Signature

```tl
chatInvitePeek#61695cb0 chat:Chat expires:int = ChatInvite;
```

## Result type

`ChatInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| chat | Chat | — | — |  |
| expires | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatInvitePeek
```

Public access: `miniproto.raw.types.ChatInvitePeek`.

## Result family

[`ChatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-invite.md)

## Relationships

- Result family: [`ChatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-invite.md)
- Related constructors: [`chatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite.md), [`chatInviteAlready`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite-already.md)
- Accepted by: [`recentMeUrlChatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/base/recent-me-url-chat-invite.md)
- Returned by: [`messages.checkChatInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/check-chat-invite.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
