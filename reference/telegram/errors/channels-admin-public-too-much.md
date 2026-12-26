# CHANNELS_ADMIN_PUBLIC_TOO_MUCH

Source: https://edm115.github.io/miniproto/reference/telegram/errors/channels-admin-public-too-much/

You're admin of too many public channels, make some channels private to change the username of this channel.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.checkUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/check-username.md), `channels.editCreator` (unavailable in this API snapshot), [`channels.getAdminedPublicChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-admined-public-channels.md), [`channels.updateUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/update-username.md), [`messages.editChatCreator()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-chat-creator.md)

## Python error class

```python
from miniproto.errors import ChannelsAdminPublicTooMuch
```

Public access: `miniproto.errors.ChannelsAdminPublicTooMuch`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
