# USER_ALREADY_PARTICIPANT

Source: https://edm115.github.io/miniproto/reference/telegram/errors/user-already-participant/

The user is already in the group.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.joinChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/join-channel.md), [`messages.addChatUser()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/add-chat-user.md), [`messages.hideChatJoinRequest()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/hide-chat-join-request.md), [`messages.importChatInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/import-chat-invite.md)

## Python error class

```python
from miniproto.errors import UserAlreadyParticipant
```

Public access: `miniproto.errors.UserAlreadyParticipant`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
