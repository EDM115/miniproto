# messages.invitedUsers

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/invited-users/

## Signature

```tl
messages.invitedUsers#7f5defa6 updates:Updates missing_invitees:Vector<MissingInvitee> = messages.InvitedUsers;
```

## Result type

`messages.InvitedUsers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| updates | Updates | — | — |  |
| missing_invitees | Vector<MissingInvitee> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesInvitedUsers
```

Public access: `miniproto.raw.types.MessagesInvitedUsers`.

## Result family

[`messages.InvitedUsers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-invited-users.md)

## Relationships

- Result family: [`messages.InvitedUsers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-invited-users.md)
- Returned by: [`channels.inviteToChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/invite-to-channel.md), [`messages.addChatUser()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/add-chat-user.md), [`messages.createChat()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/create-chat.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
