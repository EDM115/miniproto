# USER_NOT_PARTICIPANT

Source: https://edm115.github.io/miniproto/reference/telegram/errors/user-not-participant/

You're not a member of this supergroup/channel.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.getParticipant()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-participant.md), [`channels.leaveChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/leave-channel.md), [`messages.deleteChatUser()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/delete-chat-user.md), [`messages.editChatAdmin()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-chat-admin.md), [`updates.getDifference()`](https://edm115.github.io/miniproto/reference/telegram/functions/updates/get-difference.md)

## Python error class

```python
from miniproto.errors import UserNotParticipant
```

Public access: `miniproto.errors.UserNotParticipant`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
