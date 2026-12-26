# BOT_GROUPS_BLOCKED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/bot-groups-blocked/

This bot can't be added to groups.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editAdmin()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/edit-admin.md), [`channels.inviteToChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/invite-to-channel.md), [`messages.addChatUser()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/add-chat-user.md)

## Python error class

```python
from miniproto.errors import BotGroupsBlocked
```

Public access: `miniproto.errors.BotGroupsBlocked`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
