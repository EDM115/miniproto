# chatInviteAlready

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite-already/

## Signature

```tl
chatInviteAlready#5a686d7c chat:Chat = ChatInvite;
```

## Result type

`ChatInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| chat | Chat | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatInviteAlready
```

Public access: `miniproto.raw.types.ChatInviteAlready`.

## Result family

[`ChatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-invite.md)

## Relationships

- Result family: [`ChatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-invite.md)
- Related constructors: [`chatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite.md), [`chatInvitePeek`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite-peek.md)
- Accepted by: [`recentMeUrlChatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/base/recent-me-url-chat-invite.md)
- Returned by: [`messages.checkChatInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/check-chat-invite.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
