# USERS_TOO_MUCH

Source: https://edm115.github.io/miniproto/reference/telegram/errors/users-too-much/

The maximum number of users has been exceeded (to create a chat, for example).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editAdmin()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-admin.md), `channels.editCreator` (unavailable in this API snapshot), [`channels.inviteToChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/invite-to-channel.md), [`channels.joinChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/join-channel.md), [`messages.addChatUser()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/add-chat-user.md), [`messages.editChatCreator()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-chat-creator.md), [`messages.importChatInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/import-chat-invite.md)

## Python error class

```python
from miniproto.errors import UsersTooMuch
```

Public access: `miniproto.errors.UsersTooMuch`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
