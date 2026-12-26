# USER_RESTRICTED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/user-restricted/

You're spamreported, you can't create channels or chats.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`channels.createChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/create-channel.md), [`channels.editAdmin()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-admin.md), [`messages.createChat()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/create-chat.md)

## Python error class

```python
from miniproto.errors import UserRestricted
```

Public access: `miniproto.errors.UserRestricted`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
